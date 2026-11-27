#!/usr/bin/env python3
"""Validate normalized observations and compute scoped rates, never causal winners."""
import argparse
import datetime as dt
import hashlib
import json
import math
from pathlib import Path

STATES = {'processed', 'realtime_estimate', 'pending', 'suppressed', 'insufficient_data', 'unavailable'}
FORMATS = {'long_form', 'short', 'live', 'channel', 'unknown'}
COUNTS = {'thumbnail_impressions', 'thumbnail_clicks', 'views', 'engaged_views',
          'subscriber_gains', 'end_screen_impressions', 'end_screen_clicks',
          'attributed_site_sessions', 'attributed_signups'}


def iso_time(value, field):
    if not isinstance(value, str):
        raise ValueError('%s must be an ISO date or timestamp' % field)
    try:
        parsed = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
    except ValueError:
        raise ValueError('%s must be an ISO date or timestamp' % field)
    return parsed.replace(tzinfo=parsed.tzinfo or dt.timezone.utc)


def analyze(data):
    if not isinstance(data, dict) or data.get('schema') != 1 or not isinstance(data.get('observations'), list):
        raise ValueError('Expected schema1 and an observations list.')
    results = []
    seen = set()
    for item in data['observations']:
        if not isinstance(item, dict):
            raise ValueError('Each observation must be an object.')
        ident = item.get('id')
        if not isinstance(ident, str) or not ident.strip() or ident in seen:
            raise ValueError('Each observation needs a distinct nonempty id.')
        seen.add(ident)
        for field in ('source', 'observed_at', 'traffic_source'):
            if not item.get(field):
                raise ValueError('%s: missing %s' % (ident, field))
        iso_time(item['observed_at'], 'observed_at')
        if item.get('format') not in FORMATS or item.get('reporting_state') not in STATES:
            raise ValueError('%s: unsupported format or reporting state' % ident)
        start, end = item.get('period_start'), item.get('period_end')
        if start and end:
            if iso_time(end, 'period_end') < iso_time(start, 'period_start'):
                raise ValueError('%s: period_end precedes period_start' % ident)
        elif item['reporting_state'] == 'processed' or start or end or not item.get('period_label'):
            raise ValueError('%s: exact period required for processed rates; other states need a period_label when dates are unknown' % ident)
        definitions = item.get('metric_definitions', {})
        if not isinstance(definitions, dict):
            raise ValueError('%s: metric_definitions must be an object' % ident)
        metrics = item.get('metrics')
        if not isinstance(metrics, dict):
            raise ValueError('%s: metrics must be an object' % ident)
        for key, value in metrics.items():
            if value is None:
                continue
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
                raise ValueError('%s: %s must be a finite nonnegative number or null' % (ident, key))
            if key in COUNTS and int(value) != value:
                raise ValueError('%s: %s must be a count' % (ident, key))
        context_fields = ('observed_at', 'period_start', 'period_end', 'period_label', 'requested_period_start',
                          'requested_period_end', 'traffic_source', 'surface_or_export', 'filters',
                          'video_age_hours', 'metric_definitions', 'scope_consistent',
                          'attribution_scope_verified', 'platform_reported_rates')
        result = {'id': ident, 'format': item['format'], 'source': item['source'],
                  'context': {key: item[key] for key in context_fields if key in item},
                  'reporting_state': item['reporting_state'], 'observed_metrics': metrics,
                  'descriptive_rates_percent': {}, 'limitations': [], 'winner': None}
        rates = result['descriptive_rates_percent']
        limits = result['limitations']
        if not start or not end:
            limits.append('Exact report endpoints unavailable; only the source period label was recorded.')
        if item['reporting_state'] != 'processed':
            limits.append('No derived rates: data is not a processed observation.')
        elif item.get('scope_consistent') is not True or item['format'] == 'unknown':
            limits.append('No derived rates: matching scope/format not explicitly established.')
        else:
            def ratio(label, numerator, denominator, attribution=False):
                if attribution and item.get('attribution_scope_verified') is not True:
                    limits.append(label + ': attribution scope not verified.')
                    return
                a, b = metrics.get(numerator), metrics.get(denominator)
                if a is None or b is None:
                    limits.append(label + ': matching numerator/denominator unavailable.')
                elif b == 0:
                    limits.append(label + ': zero denominator; rate undefined, not zero.')
                elif a > b:
                    limits.append(label + ': numerator exceeds denominator; inspect scope/mapping.')
                else:
                    definitions = item.get('metric_definitions', {})
                    if not definitions.get(numerator) or not definitions.get(denominator):
                        limits.append(label + ': metric definitions missing; inspect report before deriving.')
                    else:
                        rates[label] = round(100 * a / b, 4)
            ratio('thumbnail_ctr', 'thumbnail_clicks', 'thumbnail_impressions')
            ratio('end_screen_element_ctr', 'end_screen_clicks', 'end_screen_impressions')
            ratio('signups_per_attributed_session', 'attributed_signups', 'attributed_site_sessions', True)
        if metrics.get('views') is not None and metrics.get('thumbnail_clicks') is None:
            limits.append('Total views are not substituted for thumbnail clicks.')
        limits.append('Descriptive only; no aggregate across formats/windows/definitions and no causal winner.')
        results.append(result)
    return {'schema': 1, 'observations': results, 'external_actions_performed': False,
            'input_semantic_sha256': hashlib.sha256(json.dumps(data, sort_keys=True, allow_nan=False).encode()).hexdigest()}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input')
    parser.add_argument('--out', required=True, help='New output JSON; existing files are refused.')
    args = parser.parse_args()
    try:
        source = Path(args.input).resolve()
        raw = source.read_bytes()
        result = analyze(json.loads(raw))
        result['input_path'] = str(source)
        result['input_file_sha256'] = hashlib.sha256(raw).hexdigest()
        result['analyzed_at'] = dt.datetime.now(dt.timezone.utc).isoformat()
        with Path(args.out).open('x') as f:
            json.dump(result, f, indent=2, allow_nan=False)
            f.write('\n')
        print(args.out)
    except (ValueError, OSError) as exc:
        parser.exit(2, str(exc) + '\n')
