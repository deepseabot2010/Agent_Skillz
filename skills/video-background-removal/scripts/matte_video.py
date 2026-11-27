#!/usr/bin/env python3
"""Local user-supplied RVM ONNX adapter; no model download or remote inference.

Outputs normalize picture to CFR and omit audio; see references/workflow.md.
"""
import argparse
from fractions import Fraction
import hashlib
import json
import math
import os
from pathlib import Path
import signal
import subprocess
import sys
import time


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def cuts_list(text):
    values = [] if not text else [int(x.strip()) for x in text.split(',')]
    if any(x < 0 for x in values) or len(set(values)) != len(values):
        raise ValueError('Cut frames must be distinct nonnegative integers in normalized sequence.')
    return sorted({0, *values})


def picture_rate(value):
    rate = Fraction(str(value))
    if rate <= 0 or float(rate) > 240:
        raise ValueError('Use a positive supported picture rate up to 240 fps.')
    return str(rate)


def worker(a):
    # Optional inference dependencies are loaded only after explicit processing.
    import numpy as np
    import onnxruntime as ort
    source = Path(a.input).resolve(); model = Path(a.model).resolve(); out = Path(a.out).resolve()
    source_hash, model_hash = digest(source), digest(model)
    probe = subprocess.run([a.ffprobe, '-v', 'error', '-show_streams', '-of', 'json', '-protocol_whitelist', 'file,pipe', str(source)],
                           check=True, capture_output=True, text=True, timeout=30)
    stream = next(x for x in json.loads(probe.stdout)['streams'] if x['codec_type'] == 'video')
    fps = picture_rate(a.fps or stream.get('avg_frame_rate', '0/0'))
    width, height = int(stream['width']), int(stream['height'])
    normalized = out / 'normalized-picture.mkv'
    subprocess.run([a.ffmpeg, '-nostdin', '-v', 'error', '-n', '-noautorotate', '-protocol_whitelist', 'file,pipe', '-i', str(source),
                    '-map', '0:v:0', '-an', '-vf', 'fps=' + fps, '-c:v', 'ffv1', str(normalized)],
                   check=True, capture_output=True)
    options = ort.SessionOptions(); options.intra_op_num_threads = a.threads
    session = ort.InferenceSession(str(model), sess_options=options, providers=['CPUExecutionProvider'])
    if {i.name for i in session.get_inputs()} != {'src', 'r1i', 'r2i', 'r3i', 'r4i', 'downsample_ratio'}:
        raise ValueError('Model does not expose the supported RVM tensor contract.')
    cuts = set(cuts_list(a.cuts)); resets = []; children = []; handles = []
    def spawn(command, log, **kwargs):
        handle = (out / log).open('wb'); handles.append(handle)
        child = subprocess.Popen(command, stderr=handle, **kwargs); children.append(child)
        return child
    def encode(name, pixel_format):
        return spawn([a.ffmpeg, '-nostdin', '-v', 'error', '-n', '-f', 'rawvideo', '-pix_fmt', pixel_format,
                      '-s', f'{width}x{height}', '-r', fps, '-i', 'pipe:0', '-an', '-c:v', 'ffv1',
                      str(out / name)], name + '.log', stdin=subprocess.PIPE)
    count = 0; recurrent = None; started = time.monotonic()
    try:
        decoder = spawn([a.ffmpeg, '-nostdin', '-v', 'error', '-noautorotate', '-protocol_whitelist', 'file,pipe', '-i', str(normalized),
                         '-map', '0:v:0', '-an', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'],
                        'decode.log', stdout=subprocess.PIPE)
        alpha_encoder = encode('alpha.mkv', 'gray')
        foreground_encoder = encode('foreground.mkv', 'rgb24')
        size = width * height * 3
        while True:
            raw = decoder.stdout.read(size)
            if not raw:
                break
            if len(raw) != size:
                raise ValueError('Incomplete decoded frame.')
            rgb = np.frombuffer(raw, dtype=np.uint8).reshape(height, width, 3)
            tensor = rgb.transpose(2, 0, 1)[None].astype(np.float32) / 255.0
            if count in cuts:
                recurrent = [np.zeros((1, 1, 1, 1), np.float32) for _ in range(4)]; resets.append(count)
            feed = {'src': tensor, 'downsample_ratio': np.array([a.ratio], np.float32),
                    **{f'r{j+1}i': recurrent[j] for j in range(4)}}
            result = session.run(None, feed)
            foreground, alpha = result[:2]; recurrent = result[2:]
            if len(recurrent) != 4 or not np.isfinite(alpha).all() or not np.isfinite(foreground).all():
                raise ValueError('Invalid model output.')
            alpha_encoder.stdin.write(np.round(np.clip(alpha[0, 0], 0, 1) * 255).astype(np.uint8).tobytes())
            foreground_encoder.stdin.write(np.round(np.clip(foreground[0].transpose(1, 2, 0), 0, 1) * 255).astype(np.uint8).tobytes())
            count += 1
        for encoder in (alpha_encoder, foreground_encoder):
            encoder.stdin.close()
        for child in children:
            if child.wait(timeout=30) != 0:
                raise ValueError('A media process failed; inspect local logs.')
        if not count or any(c >= count for c in cuts):
            raise ValueError('Empty output or cut index outside normalized sequence.')
        if digest(source) != source_hash or digest(model) != model_hash:
            raise ValueError('Source/model changed during inference.')
        report = {'schema': 1, 'status': 'processed_review_required', 'input_sha256': source_hash,
                  'model_sha256': model_hash, 'frames': count, 'fps': fps, 'dimensions': [width, height],
                  'cut_resets': resets, 'downsample_ratio': a.ratio, 'provider': 'CPUExecutionProvider',
                  'dependency_versions': {'numpy': np.__version__, 'onnxruntime': ort.__version__},
                  'elapsed_seconds': time.monotonic() - started, 'audio_included': False,
                  'rotation_metadata_applied': False, 'human_edge_quality': 'unassessed',
                  'outputs': {name: digest(out / name) for name in ['normalized-picture.mkv', 'alpha.mkv', 'foreground.mkv']},
                  'external_actions_performed': False}
        (out / 'receipt.json').write_text(json.dumps(report, indent=2) + '\n')
    finally:
        for child in children:
            if child.poll() is None:
                child.kill()
            child.wait()
        for handle in handles:
            handle.close()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input', required=True); p.add_argument('--model', required=True); p.add_argument('--out', required=True)
    p.add_argument('--ffmpeg', default='ffmpeg'); p.add_argument('--ffprobe', default='ffprobe')
    p.add_argument('--cuts', default=''); p.add_argument('--fps')
    p.add_argument('--ratio', type=float, default=.25); p.add_argument('--threads', type=int, default=4)
    p.add_argument('--timeout', type=int, default=900); p.add_argument('--worker', action='store_true', help=argparse.SUPPRESS)
    a = p.parse_args()
    created = False
    try:
        if not math.isfinite(a.ratio) or not 0 < a.ratio <= 1 or a.threads < 1 or a.timeout < 1:
            raise ValueError('Use finite ratio in (0,1], positive threads and positive timeout.')
        cuts_list(a.cuts)
        if a.fps:
            picture_rate(a.fps)
        if not Path(a.input).is_file() or not Path(a.model).is_file():
            raise ValueError('Supply existing local input and reviewed ONNX model files.')
        if a.worker:
            worker(a); return
        out = Path(a.out).absolute()
        if out.exists() or out.is_symlink():
            raise ValueError('Run directory exists; select a new revision.')
        out.mkdir(parents=True, exist_ok=False)
        created = True
        command = [sys.executable, str(Path(__file__).resolve()), *sys.argv[1:], '--worker']
        kwargs = {'start_new_session': True} if os.name != 'nt' else {'creationflags': subprocess.CREATE_NEW_PROCESS_GROUP}
        with (out / 'worker.log').open('wb') as log:
            child = subprocess.Popen(command, stdout=log, stderr=log, **kwargs)
            try:
                status = child.wait(timeout=a.timeout)
                if status:
                    raise ValueError('Matting failed; inspect worker.log and partial outputs.')
            except subprocess.TimeoutExpired:
                if os.name == 'nt':
                    subprocess.run(['taskkill', '/PID', str(child.pid), '/T', '/F'], capture_output=True, timeout=10)
                else:
                    os.killpg(child.pid, signal.SIGKILL)
                child.wait(timeout=10)
                raise ValueError('Matting timeout; partial outputs are not a finished matte.')
        print(out / 'receipt.json')
    except (ValueError, OSError, subprocess.SubprocessError, ZeroDivisionError) as exc:
        if not a.worker and created and not (out / 'receipt.json').exists():
            with (out / 'failure.json').open('x') as f:
                json.dump({'status': 'failed', 'error': str(exc), 'partial_outputs_may_exist': True}, f)
        p.exit(2, str(exc) + '\n')


if __name__ == '__main__':
    main()
