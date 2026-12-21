import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import studio
from project_tools import ProjectFiles, MAX_BYTES

class ProjectToolsTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'allowed.txt').write_text('safe content')
        (self.root / 'private.txt').write_text('private content')

    def test_allowlist_and_traversal(self):
        files = ProjectFiles(self.root, ['allowed.txt'])
        self.assertEqual(files.read('allowed.txt'), 'safe content')
        self.assertIn('denied', files.read('private.txt'))
        self.assertIn('denied', files.read('../private.txt'))
        with self.assertRaises(ValueError):
            ProjectFiles(self.root, ['../private.txt'])

    def test_symlink_changes_and_size_limit(self):
        files = ProjectFiles(self.root, ['allowed.txt'])
        (self.root / 'allowed.txt').unlink()
        (self.root / 'allowed.txt').symlink_to(self.root / 'private.txt')
        self.assertNotIn('private content', files.read('allowed.txt'))
        (self.root / 'large.txt').write_bytes(b'x' * (MAX_BYTES + 1))
        self.assertIn('exceeds', ProjectFiles(self.root, ['large.txt']).read('large.txt'))
        with self.assertRaises(ValueError):
            ProjectFiles(self.root, ['allowed.txt'])

    def test_config_and_diagnostics(self):
        config = self.root / 'team.json'
        config.write_text(json.dumps({'agents': [{'role': 'researcher', 'skill': 'source-research'}]}))
        self.assertEqual(studio.load_team(config, 'software'), [('researcher', 'source-research')])
        config.write_text(json.dumps({'agents': [{'role': '../secret', 'skill': 'source-research'}]}))
        with self.assertRaises(ValueError):
            studio.load_team(config, 'software')
        exc = ValueError('secret must not be logged')
        self.assertNotIn('secret', studio.diagnostic(exc))

    def test_edit_is_explicit_and_matches_exactly_once(self):
        files = ProjectFiles(self.root, ['allowed.txt', 'private.txt'], ['allowed.txt'])
        self.assertIn('denied', files.replace('private.txt', 'private', 'changed'))
        self.assertIn('match exactly once', files.replace('allowed.txt', 'missing', 'changed'))
        self.assertIn('no-op', files.replace('allowed.txt', 'safe', 'safe'))
        self.assertEqual((self.root / 'allowed.txt').read_text(), 'safe content')
        self.assertIn('applied', files.replace('allowed.txt', 'safe', 'improved'))
        self.assertEqual((self.root / 'allowed.txt').read_text(), 'improved content')
        with self.assertRaises(ValueError):
            ProjectFiles(self.root, ['allowed.txt'], ['private.txt'])

    def test_command_disabled_by_default_and_enabled_runs_tests(self):
        self.assertIn('denied', ProjectFiles(self.root, ['allowed.txt']).run_unittest())
        (self.root / 'tests').mkdir()
        (self.root / 'tests' / 'test_example.py').write_text('import unittest\nclass Example(unittest.TestCase):\n def test_ok(self): self.assertTrue(True)\n')
        result = ProjectFiles(self.root, ['allowed.txt'], allow_unittest=True).run_unittest()
        self.assertIn('exit_code=0', result)
        self.assertIn('OK', result)
