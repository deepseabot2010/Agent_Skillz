#!/usr/bin/env python3
"""Validate a local selection plan, not speaker identity or authenticity of consent."""
import argparse
import hashlib
import json
import math
from pathlib import Path


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def validate(plan, source):
    if not isinstance(plan, dict) or plan.get('schema') != 1 or plan.get('mode') not in ('style_only', 'identity_clone'):
        raise ValueError('Expected schema 1 and style_only or identity_clone mode.')
    actual = digest(source)
    if plan.get('source_sha256') != actual:
        raise ValueError('Plan source hash does not match the actual file.')
    duration = plan.get('source_duration_seconds')
    if not number(duration) or duration <= 0:
        raise ValueError('Record the actual positive source duration.')
    segments = plan.get('segments')
    if not isinstance(segments, list) or not segments:
        raise ValueError('Select at least one reviewed segment.')
    end_before, total = -1, 0
    for item in segments:
        if not isinstance(item, list) or len(item) != 2 or not all(number(x) for x in item):
            raise ValueError('Segments must be [start, end] numeric pairs.')
        start, end = item
        if start < 0 or end <= start or end > duration or start < end_before:
            raise ValueError('Segments must be ordered, non-overlapping and within source duration.')
        end_before = end; total += end - start
    review = plan.get('quality_review')
    if not isinstance(review, dict) or any(review.get(k) is not True for k in ('reviewed', 'single_speaker', 'no_overlapping_speech')) or not review.get('evidence'):
        raise ValueError('Record actual reviewed single-speaker/non-overlap evidence; flags are not automatic certification.')
    if plan['mode'] == 'identity_clone':
        consent = plan.get('consent')
        if not isinstance(consent, dict) or not all(isinstance(consent.get(k), str) and consent[k].strip() for k in ('speaker', 'scope', 'evidence')) or consent.get('permission_to_upload') is not True:
            raise ValueError('Identity clone plans need speaker, scope, evidence and permission to upload.')
    return {'schema': 1, 'source_sha256': actual, 'selected_seconds': round(total, 6), 'mode': plan['mode'],
            'plan_semantic_sha256': hashlib.sha256(json.dumps(plan, sort_keys=True, allow_nan=False).encode()).hexdigest(),
            'status': 'plan_fields_valid', 'identity_verified': False, 'consent_authenticity_verified': False,
            'external_actions_performed': False}


def main():
    p = argparse.ArgumentParser(description=__doc__); p.add_argument('plan'); p.add_argument('--source', required=True); p.add_argument('--out', required=True)
    a = p.parse_args()
    try:
        target = Path(a.out)
        if target.exists() or target.is_symlink():
            raise ValueError('Output exists; choose a new report path.')
        result = validate(json.loads(Path(a.plan).read_text()), a.source)
        with target.open('x') as f:
            json.dump(result, f, indent=2, allow_nan=False); f.write('\n')
        print(target)
    except (ValueError, OSError, TypeError) as exc:
        p.exit(2, str(exc) + '\n')


if __name__ == '__main__':
    main()
