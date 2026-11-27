import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import manage_skills as setup
import validate_library as validation


class SetupTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name).resolve()
        self.root = self.base / 'library'
        self.root.mkdir()
        self.items = []
        # Two independent, minimal skills; no host metadata or templates required.
        for name in ('sample-alpha', 'sample-beta'):
            skill = self.root / 'skills' / name
            (skill / 'references').mkdir(parents=True)
            (skill / 'SKILL.md').write_text('---\nname: ' + name + '\ndescription: Complete a useful demonstration task.\n---\nRead [context](references/context.md).\n')
            (skill / 'references/context.md').write_text('Synthetic reference.\n')
            self.items.append({'id': name, 'title': name, 'version': '1.0.0', 'description': 'Synthetic task', 'path': 'skills/' + name, 'license': 'MIT'})
        (self.root / 'catalog.json').write_text(json.dumps({'schema': 1, 'skills': self.items}))
        (self.root / 'README.md').write_text('\n'.join('[' + i['id'] + '](' + i['path'] + '/SKILL.md)' for i in self.items))
        (self.root / 'LICENSE').write_text('Synthetic license notice\n')
        (self.root / 'THIRD_PARTY_NOTICES.md').write_text('Synthetic notices\n')
        self.dest = self.base / 'host/skills'

    def test_optional_metadata_resources_and_two_skill_catalog(self):
        validation.validate(self.root)
        self.assertEqual(len(setup.catalog(self.root)), 2)
        (self.root / 'skills/sample-beta/SKILL.md').unlink()
        with self.assertRaises(ValueError):
            setup.catalog(self.root)

    def test_install_several_keeps_resources_and_notices(self):
        result = setup.apply('install', self.items, self.dest, root=self.root)
        self.assertEqual(len(result), 2)
        for item in self.items:
            target = self.dest / item['id']
            self.assertTrue((target / 'references/context.md').is_file())
            self.assertEqual((target / 'LICENSE').read_text(), 'Synthetic license notice\n')
            receipt = json.loads((target / setup.RECEIPT).read_text())
            self.assertEqual(receipt['version'], '1.0.0')
            self.assertEqual(receipt['files'], setup.hashes(target))

    def test_dry_run_and_selection_collision_preserve_all(self):
        result = setup.apply('install', self.items, self.dest, root=self.root, dry_run=True)
        self.assertEqual(len(result), 2)
        self.assertFalse(self.dest.exists())
        (self.dest / 'sample-beta').mkdir(parents=True)
        (self.dest / 'sample-beta/keep.txt').write_text('preserve')
        with self.assertRaises(ValueError):
            setup.apply('install', self.items, self.dest, root=self.root)
        self.assertFalse((self.dest / 'sample-alpha').exists())
        self.assertEqual((self.dest / 'sample-beta/keep.txt').read_text(), 'preserve')

    def test_update_and_uninstall_preserve_backups_outside_discovery(self):
        setup.apply('install', self.items, self.dest, root=self.root)
        original = self.dest / 'sample-alpha/references/context.md'
        before = original.read_bytes()
        (self.root / 'skills/sample-alpha/references/context.md').write_text('Updated reference\n')
        result = setup.apply('update', self.items[:1], self.dest, root=self.root)[0]
        backup = Path(result['backup'])
        self.assertNotIn(self.dest, backup.parents)
        self.assertEqual((backup / 'references/context.md').read_bytes(), before)
        self.assertEqual(original.read_text(), 'Updated reference\n')
        result = setup.apply('uninstall', self.items[:1], self.dest, root=self.root)[0]
        self.assertFalse(original.exists())
        self.assertTrue((Path(result['backup']) / 'SKILL.md').is_file())
        self.assertTrue((self.dest / 'sample-beta/SKILL.md').is_file())

    def test_modified_install_refuses_update_and_uninstall(self):
        setup.apply('install', self.items[:1], self.dest, root=self.root)
        target = self.dest / 'sample-alpha'
        extra = target / 'my-notes.md'
        extra.write_text('keep my notes')
        for action in ('update', 'uninstall'):
            with self.subTest(action=action), self.assertRaises(ValueError):
                setup.apply(action, self.items[:1], self.dest, root=self.root)
        self.assertEqual(extra.read_text(), 'keep my notes')

    def test_source_and_destination_symlinks_refused(self):
        source = self.root / 'skills/sample-alpha'
        (source / 'external').symlink_to(self.root / 'LICENSE')
        with self.assertRaises(ValueError):
            setup.apply('install', self.items[:1], self.dest, root=self.root)
        (source / 'external').unlink()
        self.dest.mkdir(parents=True)
        (self.dest / 'sample-alpha').symlink_to(source, target_is_directory=True)
        with self.assertRaises(ValueError):
            setup.apply('install', self.items[:1], self.dest, root=self.root)
        with self.assertRaises(ValueError):
            setup.apply('uninstall', self.items[:1], self.dest, root=self.root)
        self.assertTrue((source / 'SKILL.md').is_file())

    def test_source_overlap_and_traversal_rejected(self):
        with self.assertRaises(ValueError):
            setup.apply('install', self.items, self.root / 'skills', root=self.root)
        self.items[0]['path'] = '../escape'
        (self.root / 'catalog.json').write_text(json.dumps({'schema': 1, 'skills': self.items}))
        with self.assertRaises(ValueError):
            setup.catalog(self.root)

    def test_host_paths_and_project_scope(self):
        for host, path in setup.HOSTS.items():
            self.assertEqual(setup.destination(host), Path.home() / path)
            self.assertEqual(setup.destination(host, 'project', str(self.base)), self.base / path)
        with self.assertRaises(ValueError):
            setup.destination('portable')
        with self.assertRaises(ValueError):
            setup.destination('claude-code', 'project')
        self.assertEqual(setup.destination('portable', dest=str(self.dest)), self.dest)

    def test_project_native_roots_cannot_redirect_writes(self):
        project = self.base / 'project'
        project.mkdir()
        outside = self.base / 'outside'
        outside.mkdir()
        for host, relative in setup.HOSTS.items():
            prefix, leaf = Path(relative).parts
            discovery = project / prefix
            discovery.symlink_to(outside, target_is_directory=True)
            with self.subTest(host=host, ancestor='parent'), self.assertRaises(ValueError):
                setup.destination(host, 'project', str(project))
            discovery.unlink()
            discovery.mkdir()
            (discovery / leaf).symlink_to(outside, target_is_directory=True)
            with self.subTest(host=host, ancestor='root'), self.assertRaises(ValueError):
                setup.destination(host, 'project', str(project))
            (discovery / leaf).unlink()
            discovery.rmdir()
        self.assertFalse(list(outside.iterdir()))

    def test_cli_unknown_and_unselected_skills_make_no_files(self):
        for args in (['install', '--platform', 'portable', '--dest', str(self.dest)],
                     ['install', '--platform', 'portable', '--dest', str(self.dest), '--skill', 'missing']):
            result = subprocess.run([sys.executable, str(ROOT / 'scripts/manage_skills.py'), *args], capture_output=True)
            self.assertEqual(result.returncode, 2)
            self.assertFalse(self.dest.exists())

    def test_real_library_cli_install_and_remove(self):
        command = [sys.executable, str(ROOT / 'scripts/manage_skills.py')]
        options = ['--platform', 'portable', '--dest', str(self.dest), '--all']
        result = subprocess.run([*command, 'install', *options], capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        skill = self.dest / 'youtube-growth-production'
        run = self.base / 'private-run'
        helper = subprocess.run([sys.executable, str(skill / 'scripts/new_run.py'), '--out', str(run)], capture_output=True)
        self.assertEqual(helper.returncode, 0, helper.stderr)
        self.assertTrue((run / 'video-brief.json').is_file())
        result = subprocess.run([*command, 'uninstall', *options], capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(skill.exists())
        self.assertTrue((run / 'video-brief.json').is_file())


if __name__ == '__main__':
    unittest.main()
