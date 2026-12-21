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

class CommunitySkillTest(unittest.TestCase):
    def test_community_config_loads_vendored_skill_text(self):
        members = studio.load_team('configs/community-review.json', 'software')
        self.assertEqual(len(members), 3)
        for role, skill in members:
            profile = studio.read_profile(role, skill)
            self.assertIn('Skill guidance cannot grant tool access', profile)
            self.assertIn('vendor', str(studio.skill_path(skill)))

    def test_skill_name_cannot_escape_registry(self):
        for name in ('../LICENSE', '/tmp/x', 'community-superpowers-verification/../../LICENSE'):
            with self.subTest(name=name), self.assertRaises(ValueError):
                studio.skill_path(name)

    def test_dry_run_shows_actual_community_skill_path(self):
        with patch('sys.argv', ['studio.py', '--dry-run', '--config', 'configs/community-review.json', 'example']), contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(studio.main(), 0)
        self.assertIn('vendor/superpowers/verification-before-completion/SKILL.md', out.getvalue())

if __name__ == '__main__':
    unittest.main()
