#!/usr/bin/env python3
"""Build a new local handoff package; never publish or certify readiness."""
import argparse
import hashlib
import json
from pathlib import Path, PureWindowsPath
import shutil


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def build(manifest, out, base=None):
    base = Path(base or Path.cwd()).resolve(); out = Path(out).absolute()
    if out.exists() or out.is_symlink():
        raise ValueError('Output exists; choose a new kit folder.')
    if not isinstance(manifest, dict) or manifest.get('schema') != 1 or not manifest.get('title') or not manifest.get('version'):
        raise ValueError('Expected schema 1, title and version.')
    if not all(isinstance(manifest.get(k, {}), dict) for k in ('metadata', 'readiness')):
        raise ValueError('Metadata and readiness must be objects.')
    if not isinstance(manifest.get('files'), list) or not manifest['files']:
        raise ValueError('List at least one local file.')
    items, names = [], set()
    for item in manifest['files']:
        if not isinstance(item, dict) or not item.get('role'):
            raise ValueError('Each file needs a role.')
        name = item.get('filename')
        if not isinstance(name, str) or not name or name in ('.', '..') or Path(name).name != name or PureWindowsPath(name).name != name or ':' in name or name.endswith((' ', '.')) or any(ord(c)<32 for c in name):
            raise ValueError('Use a safe single-component filename.')
        if any(c in name for c in '<>"|?*') or name.split('.')[0].casefold() in {'con','prn','aux','nul', *('com'+str(i) for i in range(1,10)), *('lpt'+str(i) for i in range(1,10))}:
            raise ValueError('Filename is not portable across supported filesystems.')
        if name.casefold() in names or name.casefold() in ('receipt.json', 'failure.json'):
            raise ValueError('Duplicate or reserved kit filename.')
        names.add(name.casefold())
        source = (base / item['source']).resolve()
        if not source.is_file():
            raise ValueError('Missing source file: ' + str(source))
        before = digest(source)
        if item.get('expected_sha256') and item['expected_sha256'] != before:
            raise ValueError('Source does not match expected_sha256.')
        items.append((item['role'], source, name, before))
    out.mkdir(parents=True, exist_ok=False)
    try:
        (out / 'media').mkdir()
        copied = []
        for role, source, name, before in items:
            target = out / 'media' / name
            with source.open('rb') as src, target.open('xb') as dst:
                shutil.copyfileobj(src, dst, 1024 * 1024)
            if digest(target) != before or digest(source) != before:
                raise ValueError('Source/copy hash changed during packaging.')
            copied.append({'role': role, 'source': str(source), 'file': 'media/' + name, 'sha256': before})
        result = {'schema': 1, 'status': 'packaged_not_published', 'title': manifest['title'], 'version': manifest['version'],
                  'files': copied, 'metadata': manifest.get('metadata', {}), 'readiness': manifest.get('readiness', {}),
                  'manifest_semantic_sha256': hashlib.sha256(json.dumps(manifest, sort_keys=True, allow_nan=False).encode()).hexdigest(),
                  'external_actions_performed': False, 'creative_or_rights_certification': False}
        with (out / 'receipt.json').open('x') as f:
            json.dump(result, f, indent=2, allow_nan=False); f.write('\n')
        return result
    except Exception as exc:
        with (out / 'failure.json').open('x') as f:
            json.dump({'status': 'failed', 'error': str(exc), 'partial_destination_may_exist': True}, f)
        raise


def main():
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('manifest'); p.add_argument('--out', required=True)
    a = p.parse_args()
    try:
        source = Path(a.manifest).resolve()
        print(json.dumps(build(json.loads(source.read_text()), a.out, source.parent), indent=2))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        p.exit(2, str(exc) + '\n')


if __name__ == '__main__':
    main()
