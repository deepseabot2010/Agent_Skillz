#!/usr/bin/env python3
"""Offline catalog/layout/link/template checks; no host or third-party packages."""
import csv
import json
from pathlib import Path
import re

from manage_skills import catalog

ROOT = Path(__file__).resolve().parents[1]
SKIP = {'.git', '__pycache__', '.agents', '.claude', '.grok', 'exports', 'work', 'outputs'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(root=ROOT):
    entries = catalog(root)
    folders = {p.name for p in (root / 'skills').iterdir() if p.is_dir()}
    require(set(entries) == folders, 'Catalog must match every skill directory exactly.')
    readme = (root / 'README.md').read_text()
    for ident, item in entries.items():
        skill = root / item['path']
        require(not skill.is_symlink(), 'Skill directories must not be symlinks.')
        require(re.fullmatch(r'\d+\.\d+\.\d+', item.get('version', '')), 'Use semantic skill versions.')
        require(item.get('title') and item.get('description') and item.get('license'), 'Incomplete catalog entry.')
        require(item['path'] + '/SKILL.md' in readme, 'README catalog missing: ' + ident)
        entry = (skill / 'SKILL.md').read_text()
        front = entry.split('---', 2)
        require(len(front) == 3 and not front[0].strip(), 'Missing frontmatter: ' + ident)
        # Library authoring convention: required fields use single-line scalars.
        fields = dict(re.findall(r'^(name|description):\s*([^\n]+)$', front[1], re.M))
        name = fields.get('name', '').strip().strip('"\'')
        description = fields.get('description', '').strip().strip('"\'')
        require(name == ident and 1 <= len(description) <= 1024, 'Invalid name/description: ' + ident)
        meta = skill / 'agents/openai.yaml'
        if meta.exists():
            text = meta.read_text()
            require(re.search(r'^  display_name: "[^"\n]+"$', text, re.M), 'Invalid optional UI display name.')
            desc = re.search(r'^  short_description: "([^"\n]+)"$', text, re.M)
            require(desc and 25 <= len(desc[1]) <= 64 and '$' + ident in text, 'Invalid optional UI metadata.')
        templates = skill / 'assets/templates'
        if templates.exists():
            for template in templates.iterdir():
                if template.suffix == '.json':
                    require(isinstance(json.loads(template.read_text()), dict), 'JSON template must be an object.')
                elif template.suffix == '.csv':
                    with template.open(newline='') as f:
                        rows = list(csv.reader(f))
                    require(rows and len(rows[0]) == len(set(rows[0])), 'Invalid CSV template header.')
    for page in root.rglob('*.md'):
        if any(part in SKIP for part in page.relative_to(root).parts):
            continue
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', page.read_text()):
            if re.match(r'https?://|mailto:|#', target):
                continue
            require((page.parent / target.split('#')[0]).exists(), f'{page}: broken link {target}')
    print(f'Validated {len(entries)} skill(s), catalog, optional metadata/resources and local links.')


if __name__ == '__main__':
    validate()
