#!/usr/bin/env python3
"""List, install, update or remove selected skills without host-specific packages.

Copies files only. Never signs in, executes skill code, edits host permissions,
fetches dependencies, or calls a paid API. Replaced installs are moved to backups.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile
import uuid

ROOT = Path(__file__).resolve().parents[1]
RECEIPT = '.agent-skillz-install.json'
HOSTS = {'codex': '.agents/skills', 'claude-code': '.claude/skills', 'grok-build': '.grok/skills'}


def catalog(root=ROOT):
    data = json.loads((root / 'catalog.json').read_text())
    if data.get('schema') != 1 or not isinstance(data.get('skills'), list):
        raise ValueError('Unsupported catalog schema.')
    result = {}
    for item in data['skills']:
        ident = item['id']
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', ident) or len(ident) > 64 or ident in result:
            raise ValueError('Invalid or duplicate skill id.')
        if item['path'] != 'skills/' + ident or not (root / item['path'] / 'SKILL.md').is_file():
            raise ValueError('Catalog path must identify an existing skill.')
        result[ident] = item
    return result


def select(available, ids=None, category=None, search=None):
    if ids:
        if any(ident not in available for ident in ids):
            raise ValueError('Unknown skill; run list to see the catalog.')
        items = [available[i] for i in dict.fromkeys(ids)]
    else:
        items = list(available.values())
    if category:
        if category not in {i.get('category') for i in available.values()}:
            raise ValueError('Unknown or empty category; inspect catalog categories.')
        items = [i for i in items if i.get('category') == category]
    if search:
        words = search.casefold().split()
        items = [i for i in items if all(w in ' '.join([i['id'], i['title'], i['description'], *i.get('tags', [])]).casefold() for w in words)]
    return items


def destination(platform, scope='user', project=None, dest=None):
    if dest is not None:
        if project is not None:
            raise ValueError('Choose --dest or --project-dir, not both.')
        return Path(dest).expanduser().resolve()
    if platform == 'portable':
        raise ValueError('Portable exports require --dest <skill-root>.')
    if scope == 'project' and project is None:
        raise ValueError('Project installs require --project-dir.')
    if scope == 'user' and project is not None:
        raise ValueError('--project-dir requires --scope project.')
    base = Path(project).expanduser().resolve() if project else Path.home()
    target = base
    for part in Path(HOSTS[platform]).parts:
        target = target / part
        if target.is_symlink():
            raise ValueError('Native discovery path contains a symlink; inspect it and use --dest only for an explicitly chosen root: ' + str(target))
    return target


def hashes(directory):
    result = {}
    for path in sorted(directory.rglob('*')):
        if path.is_symlink():
            raise ValueError('Symlinks are not supported in managed copies: ' + str(path))
        if path.is_file() and path.relative_to(directory).as_posix() != RECEIPT:
            # Python may generate disposable bytecode when a helper is run.
            if '__pycache__' in path.relative_to(directory).parts:
                continue
            result[path.relative_to(directory).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def managed(target, ident):
    if target.is_symlink() or not target.is_dir():
        raise ValueError('Refusing unmanaged file, symlink or missing install: ' + str(target))
    receipt = json.loads((target / RECEIPT).read_text()) if (target / RECEIPT).is_file() else {}
    if (receipt.get('schema') != 1 or receipt.get('library') != 'deepseabot2010/Agent_Skillz'
            or receipt.get('skill') != ident or receipt.get('files') != hashes(target)):
        raise ValueError('Unmanaged or locally modified install; preserve it and choose another destination: ' + str(target))


def apply(action, items, dest, root=ROOT, dry_run=False):
    dest = Path(dest).resolve()
    sources = [(root / item['path']).resolve() for item in items]
    for source in sources:
        if dest == source or source in dest.parents or dest in source.parents:
            raise ValueError('Install destination overlaps the source skills.')
    for source in sources:
        hashes(source)  # Refuse source symlinks before copytree can dereference them.
    # Check the entire selection before touching any destination.
    for item in items:
        target = dest / item['id']
        if action == 'install':
            if target.exists() or target.is_symlink():
                raise ValueError('Destination exists; use update only for an unchanged managed copy: ' + str(target))
        else:
            managed(target, item['id'])
    if dry_run:
        return [{'action': action, 'skill': i['id'], 'destination': str(dest / i['id']), 'dry_run': True} for i in items]
    outcomes = []
    dest.mkdir(parents=True, exist_ok=True)
    for item, source in zip(items, sources):
        target = dest / item['id']
        backup = None
        # Stage beside the destination for a same-filesystem rename.
        with tempfile.TemporaryDirectory(prefix='.agent-skillz-stage-', dir=dest.parent) as temporary:
            staged = Path(temporary) / item['id']
            if action != 'uninstall':
                shutil.copytree(source, staged, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
                for notice in ('LICENSE', 'THIRD_PARTY_NOTICES.md'):
                    if not (staged / notice).exists():
                        shutil.copyfile(root / notice, staged / notice)
                receipt = {'schema': 1, 'library': 'deepseabot2010/Agent_Skillz', 'skill': item['id'],
                           'version': item['version'], 'files': hashes(staged)}
                (staged / RECEIPT).write_text(json.dumps(receipt, indent=2) + '\n')
            if action != 'install':
                backups = dest.parent / '.agent-skillz-backups'
                backups.mkdir(exist_ok=True)
                backup = backups / (item['id'] + '-' + uuid.uuid4().hex)
                target.rename(backup)
            try:
                if action != 'uninstall':
                    staged.rename(target)
            except OSError:
                if backup is not None and not target.exists():
                    backup.rename(target)
                raise
        outcomes.append({'action': action, 'skill': item['id'], 'destination': str(target),
                         'backup': str(backup) if backup else None})
    return outcomes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['list', 'install', 'update', 'uninstall'])
    parser.add_argument('--platform', choices=[*HOSTS, 'portable'])
    parser.add_argument('--scope', choices=['user', 'project'], default='user')
    parser.add_argument('--project-dir')
    parser.add_argument('--dest', help='Explicit root containing selected skill folders; required for portable exports.')
    selected = parser.add_mutually_exclusive_group()
    selected.add_argument('--skill', action='append', help='Skill id; repeat to select several.')
    selected.add_argument('--category', help='Select all current skills in one catalog category.')
    parser.add_argument('--search', help='Filter list results by words in ids, titles, descriptions or tags.')
    selected.add_argument('--all', action='store_true', help='Explicitly select every currently cataloged skill.')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    try:
        available = catalog()
        if args.action == 'list':
            print(json.dumps(select(available, args.skill, args.category, args.search), indent=2))
            return
        if args.search:
            raise ValueError('--search filters list only; use an explicit install selection.')
        if not args.platform or not (args.skill or args.all or args.category):
            raise ValueError('Choose --platform and --skill <id> (repeatable), --category <id> or explicitly --all.')
        items = select(available, args.skill, args.category)
        dest = destination(args.platform, args.scope, args.project_dir, args.dest)
        print(json.dumps(apply(args.action, items, dest, dry_run=args.dry_run), indent=2))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.exit(2, str(exc) + '\n')


if __name__ == '__main__':
    main()
