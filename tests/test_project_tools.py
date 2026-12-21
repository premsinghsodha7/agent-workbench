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
