import contextlib
import io
import unittest
from unittest.mock import patch
import studio

class StudioTest(unittest.TestCase):
    def test_all_team_profiles_load(self):
        for members in studio.TEAMS.values():
            for role, skill in members:
                self.assertIn('Mission', studio.read_profile(role, skill))
        self.assertIn('Mission', studio.read_profile('coordinator', 'handoff'))

    def test_dry_run_does_not_require_key(self):
        with patch('sys.argv', ['studio.py', '--dry-run', '--team', 'research', 'example']), patch.dict('os.environ', {}, clear=True), contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(studio.main(), 0)
        self.assertIn('researcher', out.getvalue())
        self.assertIn('No requests sent', out.getvalue())

    def test_missing_key_fails_before_network(self):
        with patch('sys.argv', ['studio.py', 'example']), patch.dict('os.environ', {}, clear=True), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(studio.main(), 2)

if __name__ == '__main__':
    unittest.main()
