#!/usr/bin/env python3
"""Offline layout/metadata/link/template checks using only Python stdlib.

This repository check complements the host's official skill validator; it does
not vendor it or claim to evaluate instruction quality or external URL health.
"""
import csv
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def validate(root=ROOT):
    skills = sorted((root / 'skills').iterdir())
    assert skills, 'No skills found'
    for skill in skills:
        assert skill.is_dir() and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', skill.name), skill
        entry = (skill / 'SKILL.md').read_text()
        front = entry.split('---', 2)
        assert len(front) == 3 and not front[0].strip(), 'Missing frontmatter'
        fields = dict(re.findall(r'^(name|description):\s*(.+)$', front[1], re.M))
        assert fields.get('name') == skill.name and len(skill.name) < 64
        assert 20 <= len(fields.get('description', '')) <= 1024
        metadata = (skill / 'agents/openai.yaml').read_text()
        assert re.search(r'^  display_name: "[^"\n]+"$', metadata, re.M)
        desc = re.search(r'^  short_description: "([^"\n]+)"$', metadata, re.M)
        assert desc and 25 <= len(desc[1]) <= 64
        assert '$' + skill.name in metadata
        assert 'allow_implicit_invocation: false' not in metadata
        for template in (skill / 'assets/templates').iterdir():
            if template.suffix == '.json':
                data = json.loads(template.read_text())
                assert data.get('schema') == 1, template
            elif template.suffix == '.csv':
                rows = list(csv.reader(template.open(newline='')))
                assert len(rows) == 1 and len(rows[0]) == len(set(rows[0])), template
            else:
                raise AssertionError('Unknown template format: ' + str(template))
    for page in root.rglob('*.md'):
        if '.git' in page.parts:
            continue
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', page.read_text()):
            if re.match(r'https?://|mailto:|#', target):
                continue
            target = target.split('#')[0]
            assert (page.parent / target).exists(), f'{page}: broken link {target}'
    print(f'Validated {len(skills)} skill(s), metadata, local links and templates.')


if __name__ == '__main__':
    validate()
