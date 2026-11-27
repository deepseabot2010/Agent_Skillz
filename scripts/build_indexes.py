#!/usr/bin/env python3
"""Generate category browsing pages from the canonical catalog; --check is read-only."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def pages(root=ROOT):
    data = json.loads((root / 'catalog.json').read_text())
    categories = data.get('categories', [])
    skills = data['skills']
    result = {}
    index = ['# Browse Skills', '', 'Choose a category, or search the [catalog](../catalog.json) with the CLI. Each skill is installed independently; category pages are navigation, not duplicate packages.', '', '| Category | Skills | Purpose |', '| --- | ---: | --- |']
    for category in categories:
        ident = category['id']; items = [i for i in skills if i.get('category') == ident]
        index.append(f"| [{category['title']}]({ident}/README.md) | {len(items)} | {category['description']} |")
        body = [f"# {category['title']}", '', category['description'], '', '[All categories](../README.md) · [Setup guide](../../README.md#for-people-setup-from-start-to-finish)', '', '| Skill | What it does |', '| --- | --- |']
        for item in sorted(items, key=lambda i: i['title']):
            body.append(f"| [{item['title']}](../../{item['path']}/SKILL.md) | {item['description']} |")
        body += ['', 'List this category:', '', '```sh', f'python3 scripts/manage_skills.py list --category {ident}', '```', '', 'Install only this category (preview first; replace the platform as needed):', '', '```sh', f'python3 scripts/manage_skills.py install --platform claude-code --category {ident} --dry-run', '```', '', 'Commands run from the repository root. Remove --dry-run to copy the current selection after review. New skills added later are not silently installed into existing copies.']
        result[f'categories/{ident}/README.md'] = '\n'.join(body) + '\n'
    index += ['', '```sh', 'python3 scripts/manage_skills.py list --search captions', 'python3 scripts/manage_skills.py list --category audio-production', '```', '', 'Canonical packages stay in skills/<skill-id>/ for stable installations across hosts. Categories and tags are defined in catalog.json; adding a new category does not require moving existing skill folders. Do not add empty categories or duplicate skill copies.']
    result['categories/README.md'] = '\n'.join(index) + '\n'
    return result


def generate(root=ROOT, check=False):
    expected = pages(root)
    actual = {p.relative_to(root).as_posix() for p in (root / 'categories').rglob('*.md')} if (root / 'categories').exists() else set()
    if check:
        if actual != set(expected) or any(not (root / p).exists() or (root / p).read_text() != text for p, text in expected.items()):
            raise ValueError('Category indexes are stale; run python3 scripts/build_indexes.py and review changes.')
    else:
        if actual - set(expected):
            raise ValueError('Obsolete category pages remain; reconcile them deliberately before regeneration.')
        for path, text in expected.items():
            target = root / path; target.parent.mkdir(parents=True, exist_ok=True); target.write_text(text)
    return len(expected)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__); parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    print(f'{generate(check=args.check)} category pages verified.' if args.check else f'{generate()} category pages generated.')
