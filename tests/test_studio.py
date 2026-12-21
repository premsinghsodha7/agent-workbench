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

    def test_office_team_preview_contains_configured_roles(self):
        with patch('sys.argv', ['studio.py', '--dry-run', '--config', 'configs/office-team.json', 'example']), patch.dict('os.environ', {}, clear=True), contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(studio.main(), 0)
        for role in ('project-manager', 'software-architect', 'software-engineer', 'quality-engineer', 'coordinator'):
            self.assertIn(role, out.getvalue())
        self.assertIn('No requests sent', out.getvalue())

    def test_new_team_examples_preview_without_network(self):
        for config, roles in (
            ('configs/assurance-team.json', ('requirements-analyst', 'risk-analyst', 'evaluation-engineer', 'quality-engineer')),
            ('configs/stakeholder-team.json', ('stakeholder-analyst', 'researcher', 'writer-editor', 'knowledge-steward')),
        ):
            with self.subTest(config=config), patch('sys.argv', ['studio.py', '--dry-run', '--config', config, 'example']), patch.dict('os.environ', {}, clear=True), contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(studio.main(), 0)
                for role in roles:
                    self.assertIn(role, out.getvalue())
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

class VerificationGateTest(unittest.TestCase):
    def test_gate_requires_success_and_nonzero_tests(self):
        self.assertTrue(studio.evaluate_unittest('exit_code=0\nRan 2 tests in 0.01s\n\nOK\n'))
        self.assertTrue(studio.evaluate_unittest('exit_code=0\nRan 1 test in 0.01s\n'))
        for output in ('exit_code=0\nRan 0 tests in 0.01s\n', 'exit_code=1\nRan 2 tests in 0.01s\n', 'Command timed out', 'exit_code=0\nOK'):
            with self.subTest(output=output):
                self.assertFalse(studio.evaluate_unittest(output))

    def test_gate_needs_explicit_command_permission(self):
        with patch('sys.argv', ['studio.py', '--dry-run', '--require-unittest-pass', 'example']), contextlib.redirect_stderr(io.StringIO()) as out:
            self.assertEqual(studio.main(), 2)
        self.assertIn('requires --allow-unittest', out.getvalue())

    def test_gate_overrides_claimed_success(self):
        import tempfile
        from pathlib import Path
        async def successful_team(*args, **kwargs):
            return ['## specialist\nClaimed success'], 'Success', None
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, 'allowed.txt').write_text('example')
            argv = ['studio.py', '--project', directory, '--allow-file', 'allowed.txt', '--allow-unittest', '--require-unittest-pass', 'example']
            for output, expected in [('exit_code=1\nRan 1 test in 0.1s\nFAILED', 1), ('exit_code=0\nRan 1 test in 0.1s\nOK', 0)]:
                with self.subTest(output=output), patch('sys.argv', argv), patch.dict('os.environ', {'OPENAI_API_KEY': 'synthetic'}), patch.object(studio, 'run_team', successful_team), patch.object(studio.ProjectFiles, 'run_unittest', return_value=output), contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(studio.main(), expected)

    def test_failed_agent_skips_independent_gate(self):
        import tempfile
        from pathlib import Path
        async def failed_team(*args, **kwargs):
            return ['## specialist\nFailed'], None, 'Specialist failed.'
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, 'allowed.txt').write_text('example')
            argv = ['studio.py', '--project', directory, '--allow-file', 'allowed.txt', '--allow-unittest', '--require-unittest-pass', 'example']
            with patch('sys.argv', argv), patch.dict('os.environ', {'OPENAI_API_KEY': 'synthetic'}), patch.object(studio, 'run_team', failed_team), patch.object(studio.ProjectFiles, 'run_unittest') as gate, contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(studio.main(), 1)
                gate.assert_not_called()

if __name__ == '__main__':
    unittest.main()
