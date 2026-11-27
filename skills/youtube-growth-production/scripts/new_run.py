#!/usr/bin/env python3
"""Create a local evidence workspace; performs no external actions."""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import shutil


def create_run(destination, label):
    skill = Path(__file__).resolve().parents[1]
    destination = Path(destination).expanduser().resolve()
    destination.mkdir(parents=True, exist_ok=False)
    copied = {}
    for source in sorted((skill / 'assets/templates').iterdir()):
        if source.is_file():
            target = destination / source.name
            shutil.copyfile(source, target)
            copied[source.name] = hashlib.sha256(target.read_bytes()).hexdigest()
    manifest = {
        'schema': 1, 'label': label,
        'created_at': dt.datetime.now(dt.timezone.utc).isoformat(),
        'skill': str(skill),
        'skill_sha256': hashlib.sha256((skill / 'SKILL.md').read_bytes()).hexdigest(),
        'templates': copied, 'external_actions_performed': False,
        'publication_authority': None,
    }
    (destination / 'Run manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    return destination


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', required=True, help='New destination; existing directories are refused.')
    parser.add_argument('--label', default='YouTube work')
    args = parser.parse_args()
    try:
        print(create_run(args.out, args.label))
    except FileExistsError:
        parser.exit(2, 'Destination already exists; choose a new revision path.\n')
