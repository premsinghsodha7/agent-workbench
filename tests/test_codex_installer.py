import contextlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('codex_installer', ROOT / 'scripts/install_codex_skills.py')
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)

class CodexInstallerTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.project = Path(self.tmp.name)
        (self.project / 'AGENTS.md').write_text('existing project rules')

    def test_preview_does_not_write(self):
        paths = installer.install(self.project, ['discovery', 'verification'])
        self.assertEqual([p.name for p in paths], ['discovery', 'verification'])
        self.assertFalse((self.project / '.agents').exists())
        self.assertEqual((self.project / 'AGENTS.md').read_text(), 'existing project rules')

    def test_apply_copies_skills_and_license_without_touching_instructions(self):
        installer.install(self.project, ['discovery', 'verification'], apply=True)
        for name in ('discovery', 'verification'):
            skill = self.project / '.agents' / 'skills' / name
            self.assertEqual((skill / 'SKILL.md').read_bytes(), (ROOT / 'skills' / name / 'SKILL.md').read_bytes())
            self.assertEqual((skill / 'LICENSE').read_bytes(), (ROOT / 'LICENSE').read_bytes())
        self.assertEqual((self.project / 'AGENTS.md').read_text(), 'existing project rules')

    def test_existing_folder_is_never_overwritten_and_preflight_is_complete(self):
        existing = self.project / '.agents' / 'skills' / 'verification'
        existing.mkdir(parents=True)
        (existing / 'SKILL.md').write_text('existing')
        with self.assertRaises(ValueError):
            installer.install(self.project, ['discovery', 'verification'], apply=True)
        self.assertFalse((existing.parent / 'discovery').exists())
        self.assertEqual((existing / 'SKILL.md').read_text(), 'existing')

    def test_invalid_names_and_symlink_destinations_are_rejected(self):
        for name in ('../discovery', 'missing', 'discovery/extra'):
            with self.subTest(name=name), self.assertRaises(ValueError):
                installer.install(self.project, [name], apply=True)
        outside = self.project / 'outside'
        outside.mkdir()
        (self.project / '.agents').symlink_to(outside, target_is_directory=True)
        with self.assertRaises(ValueError):
            installer.install(self.project, ['discovery'], apply=True)
        self.assertEqual(list(outside.iterdir()), [])

    def test_list_is_read_only(self):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(installer.main(['--list']), 0)
        self.assertIn('verification', output.getvalue())
        self.assertFalse((self.project / '.agents').exists())

    def test_all_installs_only_first_party_catalog(self):
        with contextlib.redirect_stdout(io.StringIO()):
            result = installer.main(['--target', str(self.project), '--all', '--apply'])
        self.assertEqual(result, 0)
        installed = sorted(p.name for p in (self.project / '.agents' / 'skills').iterdir())
        self.assertEqual(installed, installer.available_skills())
        self.assertNotIn('systematic-debugging', installed)
        self.assertEqual((self.project / 'AGENTS.md').read_text(), 'existing project rules')

    def test_host_specific_locations_and_legacy_default(self):
        for host, folder in [('codex', '.agents'), ('antigravity', '.agents'), ('claude', '.claude'), ('gemini', '.gemini')]:
            with self.subTest(host=host), tempfile.TemporaryDirectory() as directory:
                target = Path(directory)
                installer.install(target, ['verification'], apply=True, host=host)
                self.assertTrue((target / folder / 'skills' / 'verification' / 'SKILL.md').is_file())
        with self.assertRaises(ValueError):
            installer.install(self.project, ['verification'], host='unknown')

    def test_host_directory_symlink_is_rejected(self):
        outside = self.project / 'outside-host'
        outside.mkdir()
        (self.project / '.claude').symlink_to(outside, target_is_directory=True)
        with self.assertRaises(ValueError):
            installer.install(self.project, ['verification'], apply=True, host='claude')
        self.assertEqual(list(outside.iterdir()), [])
