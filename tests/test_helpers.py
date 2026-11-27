import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/youtube-growth-production'


def module(name):
    spec = importlib.util.spec_from_file_location(name, SKILL / 'scripts' / (name + '.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


METRICS = module('analyze_metrics')
RUN = module('new_run')
FIXTURE = json.loads((ROOT / 'tests/fixtures/observations.json').read_text())


class MetricsTests(unittest.TestCase):
    def setUp(self):
        self.data = copy.deepcopy(FIXTURE)
        self.obs = self.data['observations'][0]

    def result(self):
        return METRICS.analyze(self.data)['observations'][0]

    def test_matching_rates_preserve_provenance_not_winners(self):
        result = self.result()
        self.assertEqual(result['descriptive_rates_percent'], {'thumbnail_ctr': 5, 'end_screen_element_ctr': 10})
        self.assertIsNone(result['winner'])
        self.assertEqual(result['source'], self.obs['source'])
        for key in ('period_label', 'requested_period_end', 'filters', 'metric_definitions', 'video_age_hours'):
            self.assertEqual(result['context'][key], self.obs[key])

    def test_views_are_never_thumbnail_clicks(self):
        del self.obs['metrics']['thumbnail_clicks']
        self.assertNotIn('thumbnail_ctr', self.result()['descriptive_rates_percent'])

    def test_zero_missing_and_unmatched_scope(self):
        for change in ({'thumbnail_impressions': 0}, {'thumbnail_clicks': None}, {'thumbnail_clicks': 1001}):
            with self.subTest(change=change):
                self.obs['metrics'] = {**FIXTURE['observations'][0]['metrics'], **change}
                self.assertNotIn('thumbnail_ctr', self.result()['descriptive_rates_percent'])
        self.obs['scope_consistent'] = False
        self.assertFalse(self.result()['descriptive_rates_percent'])
        self.obs['scope_consistent'] = True
        self.obs['format'] = 'unknown'
        self.assertFalse(self.result()['descriptive_rates_percent'])

    def test_nonprocessed_states_never_derive_rates(self):
        for state in METRICS.STATES - {'processed'}:
            with self.subTest(state=state):
                self.obs['reporting_state'] = state
                self.assertFalse(self.result()['descriptive_rates_percent'])

    def test_relative_period_without_invented_dates(self):
        self.obs.update(reporting_state='pending', period_start=None, period_end=None, period_label='Last 28 days')
        result = self.result()
        self.assertEqual(result['context']['period_label'], 'Last 28 days')
        self.assertIsNone(result['context']['period_start'])
        self.assertFalse(result['descriptive_rates_percent'])
        self.obs['reporting_state'] = 'processed'
        with self.assertRaises(ValueError):
            self.result()

    def test_reversed_partial_and_invalid_periods_rejected(self):
        for start, end in [('2026-11-08', '2026-11-01'), ('2026-11-01', None), ('bad', '2026-11-07')]:
            with self.subTest(start=start, end=end):
                self.obs.update(period_start=start, period_end=end)
                with self.assertRaises(ValueError):
                    self.result()

    def test_invalid_counts_and_duplicate_ids_rejected(self):
        for value in (-1, 1.5, True, float('inf'), '50'):
            with self.subTest(value=value):
                self.obs['metrics']['thumbnail_clicks'] = value
                with self.assertRaises(ValueError):
                    self.result()
        self.setUp()
        self.data['observations'].append(copy.deepcopy(self.obs))
        with self.assertRaises(ValueError):
            self.result()

    def test_definitions_and_attribution_required(self):
        self.obs['metric_definitions'] = {}
        self.assertFalse(self.result()['descriptive_rates_percent'])
        self.setUp()
        self.assertNotIn('signups_per_attributed_session', self.result()['descriptive_rates_percent'])
        self.obs['attribution_scope_verified'] = True
        self.assertEqual(self.result()['descriptive_rates_percent']['signups_per_attributed_session'], 10)

    def test_malformed_shapes_raise_clear_validation_errors(self):
        for data in (None, [], {'schema': 1, 'observations': [None]}):
            with self.subTest(data=data), self.assertRaises(ValueError):
                METRICS.analyze(data)
        for field, value in (('id', []), ('id', '  '), ('metric_definitions', [])):
            self.setUp()
            self.obs[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.result()

    def test_cli_hashes_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / 'input.json'
            out = Path(tmp) / 'analysis.json'
            source.write_text(json.dumps(self.data))
            cmd = [sys.executable, str(SKILL / 'scripts/analyze_metrics.py'), str(source), '--out', str(out)]
            self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            before = out.read_bytes()
            result = json.loads(before)
            self.assertEqual(result['input_file_sha256'], hashlib.sha256(source.read_bytes()).hexdigest())
            self.assertEqual(result['input_path'], str(source.resolve()))
            self.assertIn('input_semantic_sha256', result)
            self.assertFalse(result['external_actions_performed'])
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertEqual(out.read_bytes(), before)


class RunTests(unittest.TestCase):
    def test_fresh_workspace_templates_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / 'new-run'
            RUN.create_run(out, 'Synthetic tutorial brief')
            manifest = json.loads((out / 'Run manifest.json').read_text())
            self.assertEqual(len(manifest['templates']), 10)
            self.assertIsNone(manifest['publication_authority'])
            self.assertFalse(manifest['external_actions_performed'])
            for name, digest in manifest['templates'].items():
                self.assertEqual(hashlib.sha256((out / name).read_bytes()).hexdigest(), digest)
            sentinel = out / 'notes.txt'
            sentinel.write_text('preserve')
            with self.assertRaises(FileExistsError):
                RUN.create_run(out, 'second')
            self.assertEqual(sentinel.read_text(), 'preserve')

    def test_symlink_install_preserves_resource_resolution(self):
        with tempfile.TemporaryDirectory() as tmp:
            destination = Path(tmp) / '.agents/skills/youtube-growth-production'
            destination.parent.mkdir(parents=True)
            destination.symlink_to(SKILL, target_is_directory=True)
            out = Path(tmp) / 'run'
            result = subprocess.run([sys.executable, str(destination / 'scripts/new_run.py'), '--out', str(out)], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((out / 'video-brief.json').is_file())
            destination.unlink()
            self.assertTrue((SKILL / 'SKILL.md').is_file())


if __name__ == '__main__':
    unittest.main()
