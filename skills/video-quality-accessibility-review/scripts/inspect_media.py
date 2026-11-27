#!/usr/bin/env python3
"""Inspect a local file; technical checks never claim creative/audio review."""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import subprocess


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def inspect(source, ffprobe='ffprobe', ffmpeg='ffmpeg', decode=False, timeout=120):
    source = Path(source).resolve()
    if not source.is_file() or timeout <= 0:
        raise ValueError('Use an existing local media file and a positive timeout.')
    before = digest(source)
    probe = subprocess.run([ffprobe, '-v', 'error', '-show_format', '-show_streams', '-of', 'json', '-protocol_whitelist', 'file,pipe', str(source)],
                           capture_output=True, text=True, check=True, timeout=timeout)
    metadata = json.loads(probe.stdout)
    if not metadata.get('streams'):
        raise ValueError('No media streams detected.')
    decode_state = 'not_run'
    if decode:
        subprocess.run([ffmpeg, '-nostdin', '-v', 'error', '-xerror', '-protocol_whitelist', 'file,pipe', '-i', str(source),
                        '-map', '0:v?', '-map', '0:a?', '-f', 'null', '-'],
                       capture_output=True, check=True, timeout=timeout)
        decode_state = 'completed'
    if digest(source) != before:
        raise ValueError('Source changed during inspection; evidence invalid.')
    return {'schema': 1, 'source': str(source), 'source_sha256': before, 'source_unchanged': True,
            'checked_at': dt.datetime.now(dt.timezone.utc).isoformat(), 'metadata': metadata,
            'full_stream_decode': decode_state, 'creative_review': 'unassessed', 'listening_review': 'unassessed',
            'caption_accuracy': 'unassessed', 'external_actions_performed': False}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source'); p.add_argument('--out', required=True)
    p.add_argument('--ffprobe', default='ffprobe'); p.add_argument('--ffmpeg', default='ffmpeg')
    p.add_argument('--decode', action='store_true'); p.add_argument('--timeout', type=int, default=120)
    a = p.parse_args()
    try:
        target = Path(a.out)
        if target.exists() or target.is_symlink():
            raise ValueError('Output exists; choose a new report path.')
        result = inspect(a.source, a.ffprobe, a.ffmpeg, a.decode, a.timeout)
        with target.open('x') as f:
            json.dump(result, f, indent=2, allow_nan=False); f.write('\n')
        print(target)
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        p.exit(2, str(exc) + '\n')


if __name__ == '__main__':
    main()
