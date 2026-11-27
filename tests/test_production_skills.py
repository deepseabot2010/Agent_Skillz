import copy
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import manage_skills
import build_indexes


def load(slug, name):
    spec = importlib.util.spec_from_file_location(slug.replace('-', '_') + name, ROOT / 'skills' / slug / 'scripts' / (name + '.py'))
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module


INGEST = load('recording-setup-media-ingest', 'ingest')
KIT = load('video-release-delivery-kits', 'build_kit')
VOICE = load('voice-casting-auditions', 'check_sample_plan')
MEDIA = load('video-quality-accessibility-review', 'inspect_media')
MATTE = load('video-background-removal', 'matte_video')
FF = os.environ.get('AGENT_SKILLZ_FFMPEG') or shutil.which('ffmpeg')
FP = os.environ.get('AGENT_SKILLZ_FFPROBE') or shutil.which('ffprobe')


class ArtifactTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name).resolve()
        self.source = self.base / 'source.bin'; self.source.write_bytes(b'synthetic media bytes')

    def test_ingest_preserves_source_and_handles_receipt_named_source(self):
        source = self.base / 'receipt.json'; source.write_bytes(b'original')
        result = INGEST.ingest(source, self.base / 'take')
        self.assertEqual(result['status'], 'verified_copy')
        self.assertFalse(result['source_deleted'])
        self.assertEqual(source.read_bytes(), (self.base / 'take/media/receipt.json').read_bytes())
        self.assertEqual(result['sha256'], INGEST.digest(source))
        with self.assertRaises(ValueError):
            INGEST.ingest(source, self.base / 'take')

    def manifest(self):
        return {'schema': 1, 'title': 'Synthetic lesson', 'version': 'v1',
                'files': [{'role': 'video', 'source': str(self.source), 'filename': 'lesson.bin',
                           'expected_sha256': KIT.digest(self.source)}], 'readiness': {'status': 'draft'}}

    def test_kit_hashes_and_readiness_are_not_approval(self):
        result = KIT.build(self.manifest(), self.base / 'kit')
        self.assertEqual(result['status'], 'packaged_not_published')
        self.assertFalse(result['creative_or_rights_certification'])
        self.assertFalse(result['external_actions_performed'])
        self.assertEqual(result['readiness']['status'], 'draft')
        self.assertEqual((self.base / 'kit/media/lesson.bin').read_bytes(), self.source.read_bytes())
        with self.assertRaises(ValueError):
            KIT.build(self.manifest(), self.base / 'kit')

    def test_kit_rejects_bad_hash_and_unsafe_or_colliding_filenames_before_writes(self):
        for name in ('../escape', 'a/b', 'a\\b', 'CON.txt', 'bad:name', 'bad?name', 'receipt.json'):
            data = self.manifest(); data['files'][0]['filename'] = name
            with self.subTest(name=name), self.assertRaises(ValueError):
                KIT.build(data, self.base / 'kit')
            self.assertFalse((self.base / 'kit').exists())
        data = self.manifest(); data['metadata'] = []
        with self.assertRaises(ValueError):
            KIT.build(data, self.base / 'kit')
        self.assertFalse((self.base / 'kit').exists())
        data = self.manifest(); data['files'][0]['expected_sha256'] = 'wrong'
        with self.assertRaises(ValueError):
            KIT.build(data, self.base / 'kit')
        data = self.manifest(); data['files'].append({**data['files'][0], 'filename': 'LESSON.BIN'})
        with self.assertRaises(ValueError):
            KIT.build(data, self.base / 'kit')
        self.assertFalse((self.base / 'kit').exists())

    def plan(self):
        return {'schema': 1, 'mode': 'style_only', 'source_sha256': VOICE.digest(self.source),
                'source_duration_seconds': 30, 'segments': [[0, 10], [15, 25]],
                'quality_review': {'reviewed': True, 'single_speaker': True, 'no_overlapping_speech': True,
                                   'evidence': 'Synthetic assertion for validation test only.'}}

    def test_style_plan_does_not_claim_identity_or_consent(self):
        result = VOICE.validate(self.plan(), self.source)
        self.assertEqual(result['selected_seconds'], 20)
        self.assertFalse(result['identity_verified'])
        self.assertFalse(result['consent_authenticity_verified'])
        self.assertFalse(result['external_actions_performed'])

    def test_clone_needs_scoped_permission_fields(self):
        plan = self.plan(); plan['mode'] = 'identity_clone'
        with self.assertRaises(ValueError):
            VOICE.validate(plan, self.source)
        plan['consent'] = {'speaker': 'Synthetic speaker', 'scope': 'test only', 'evidence': 'Synthetic fixture', 'permission_to_upload': True}
        result = VOICE.validate(plan, self.source)
        self.assertFalse(result['consent_authenticity_verified'])

    def test_voice_rejects_out_of_scope_and_unreviewed_samples(self):
        for segments in ([[10, 5]], [[0, 31]], [[0, 10], [9, 12]], [[True, 4]], [[0, float('nan')]]):
            plan = self.plan(); plan['segments'] = segments
            with self.subTest(segments=segments), self.assertRaises(ValueError):
                VOICE.validate(plan, self.source)
        plan = self.plan(); plan['source_sha256'] = 'stale'
        with self.assertRaises(ValueError):
            VOICE.validate(plan, self.source)
        plan = self.plan(); plan['quality_review']['reviewed'] = False
        with self.assertRaises(ValueError):
            VOICE.validate(plan, self.source)

    def test_matting_cut_and_rate_validation(self):
        self.assertEqual(MATTE.cuts_list('12,24'), [0, 12, 24])
        for value in ('-1', '2,2', 'x'):
            with self.assertRaises(ValueError):
                MATTE.cuts_list(value)
        for value in ('0', '-3', '300', 'nan'):
            with self.assertRaises(ValueError):
                MATTE.picture_rate(value)
        self.assertEqual(MATTE.picture_rate('30000/1001'), '30000/1001')

    def test_matting_existing_output_is_untouched_without_loading_inference(self):
        out = self.base / 'exists'; out.mkdir(); (out / 'keep').write_text('preserve')
        script = ROOT / 'skills/video-background-removal/scripts/matte_video.py'
        result = subprocess.run([sys.executable, str(script), '--input', str(self.source), '--model', str(self.source), '--out', str(out)], capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(list(out.iterdir()), [out / 'keep'])

    @unittest.skipUnless(FF and FP, 'FFmpeg/ffprobe not installed; optional media integration test')
    def test_synthetic_media_probe_and_decode_keep_creative_status_unassessed(self):
        media = self.base / 'tone.wav'
        subprocess.run([FF, '-nostdin', '-v', 'error', '-f', 'lavfi', '-i', 'sine=frequency=440:duration=0.2', '-c:a', 'pcm_s16le', str(media)], check=True, capture_output=True)
        result = MEDIA.inspect(media, FP, FF, decode=True)
        self.assertEqual(result['full_stream_decode'], 'completed')
        self.assertEqual(result['source_sha256'], MEDIA.digest(media))
        self.assertEqual(result['creative_review'], 'unassessed')
        self.assertEqual(result['listening_review'], 'unassessed')


class CatalogTests(unittest.TestCase):
    def test_category_and_search_selection_do_not_mix_packages(self):
        entries = manage_skills.catalog()
        video = manage_skills.select(entries, category='video-production')
        self.assertIn('video-quality-accessibility-review', {i['id'] for i in video})
        self.assertNotIn('youtube-growth-production', {i['id'] for i in video})
        self.assertTrue(all(i['category'] == 'video-production' for i in video))
        result = manage_skills.select(entries, search='voice auditions')
        self.assertEqual([i['id'] for i in result], ['voice-casting-auditions'])
        self.assertFalse(manage_skills.select(entries, search='unmatchedtopic'))
        with self.assertRaises(ValueError):
            manage_skills.select(entries, category='missing')

    def test_generated_navigation_detects_catalog_drift(self):
        build_indexes.generate(check=True)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copy(ROOT / 'catalog.json', root / 'catalog.json')
            build_indexes.generate(root)
            data = json.loads((root / 'catalog.json').read_text()); data['skills'][0]['title'] = 'Changed'
            (root / 'catalog.json').write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                build_indexes.generate(root, check=True)

    def test_category_dry_run_never_writes_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'skills'
            result = subprocess.run([sys.executable, str(ROOT / 'scripts/manage_skills.py'), 'install', '--platform', 'portable', '--category', 'audio-production', '--dest', str(dest), '--dry-run'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual({i['skill'] for i in json.loads(result.stdout)}, {i['id'] for i in manage_skills.select(manage_skills.catalog(), category='audio-production')})
            self.assertFalse(dest.exists())


if __name__ == '__main__':
    unittest.main()
