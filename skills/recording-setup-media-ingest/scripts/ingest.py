#!/usr/bin/env python3
"""Copy a take into a fresh folder with checksums; never delete or upload source."""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import shutil


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def ingest(source, out):
    source, out = Path(source).resolve(), Path(out).absolute()
    if not source.is_file():
        raise ValueError('Source must be an existing local file.')
    if out.exists() or out.is_symlink():
        raise ValueError('Destination exists; choose a new take folder.')
    before = digest(source)
    out.mkdir(parents=True, exist_ok=False)
    try:
        if shutil.disk_usage(out).free < source.stat().st_size:
            raise ValueError('Insufficient free disk space.')
        # Separate media folder prevents a source named receipt.json from colliding.
        media = out / 'media'; media.mkdir()
        target = media / source.name
        with source.open('rb') as src, target.open('xb') as dst:
            shutil.copyfileobj(src, dst, 1024 * 1024)
        if digest(target) != before or digest(source) != before:
            raise ValueError('Source or copied content changed during ingest.')
        result = {'schema': 1, 'status': 'verified_copy', 'source': str(source), 'destination': str(target),
                  'sha256': before, 'source_unchanged': True, 'source_deleted': False,
                  'at': dt.datetime.now(dt.timezone.utc).isoformat(), 'records_audio': False}
        with (out / 'receipt.json').open('x') as f:
            json.dump(result, f, indent=2); f.write('\n')
        return result
    except Exception as exc:
        with (out / 'failure.json').open('x') as f:
            json.dump({'status': 'failed', 'error': str(exc), 'partial_destination_may_exist': True,
                       'source_deleted': False}, f, indent=2)
        raise


def main():
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('source'); p.add_argument('--out', required=True)
    a = p.parse_args()
    try:
        print(json.dumps(ingest(a.source, a.out), indent=2))
    except (OSError, ValueError) as exc:
        p.exit(2, str(exc) + '\n')


if __name__ == '__main__':
    main()
