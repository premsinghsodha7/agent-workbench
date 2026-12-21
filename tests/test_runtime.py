import asyncio
import contextlib
import io
import unittest
from unittest.mock import patch
from types import SimpleNamespace
import studio

try:
    import agents
except ImportError:
    agents = None

@unittest.skipIf(agents is None, 'optional SDK is not installed')
class RuntimeTest(unittest.TestCase):
    def test_parallel_reports_and_failure_reach_coordinator(self):
        async def fake_run(agent, content, **kwargs):
            if agent.name == 'data-analyst':
                raise ValueError('synthetic failure')
            if agent.name == 'coordinator':
                self.assertIn('FAILED: ValueError', content)
                self.assertIn('researcher', content)
                return SimpleNamespace(final_output='synthesis')
            return SimpleNamespace(final_output=f'{agent.name} result')
        with patch.object(agents.Runner, 'run', side_effect=fake_run):
            reports, result, error = asyncio.run(studio.run_team('example', 'research', 'gpt-4.1-mini'))
        self.assertEqual(len(reports), 3)
        self.assertEqual(result, 'synthesis')
        self.assertIn('specialists failed', error)
        self.assertTrue(any('FAILED: ValueError' in r for r in reports))

    def test_coordinator_failure_preserves_reports(self):
        async def fake_run(agent, content, **kwargs):
            if agent.name == 'coordinator':
                raise RuntimeError('synthetic failure')
            return SimpleNamespace(final_output=f'{agent.name} result')
        with patch.object(agents.Runner, 'run', side_effect=fake_run):
            reports, result, error = asyncio.run(studio.run_team('example', 'software', 'gpt-4.1-mini'))
        self.assertEqual(len(reports), 3)
        self.assertIsNone(result)
        self.assertIn('Coordinator failed', error)

    def test_all_specialists_fail_skips_coordinator(self):
        called = []
        async def fake_run(agent, content, **kwargs):
            called.append(agent.name)
            raise RuntimeError('synthetic failure')
        with patch.object(agents.Runner, 'run', side_effect=fake_run):
            reports, result, error = asyncio.run(studio.run_team('example', 'software', 'gpt-4.1-mini'))
        self.assertEqual(len(reports), 3)
        self.assertIsNone(result)
        self.assertIn('coordinator was not run', error)
        self.assertNotIn('coordinator', called)

    def test_progress_reports_specialists_and_coordinator(self):
        async def fake_run(agent, content, **kwargs):
            return SimpleNamespace(final_output='done')
        output = io.StringIO()
        with patch.object(agents.Runner, 'run', side_effect=fake_run), contextlib.redirect_stderr(output):
            asyncio.run(studio.run_team('example', 'software', 'gpt-4.1-mini'))
        self.assertIn('[software-architect] Starting', output.getvalue())
        self.assertIn('[software-architect] Completed', output.getvalue())
        self.assertIn('[coordinator] Completed', output.getvalue())

    def test_writer_runs_before_other_specialists(self):
        order = []
        async def fake_run(agent, content, **kwargs):
            order.append(agent.name)
            return SimpleNamespace(final_output='done')
        class FakeProject:
            paths = {'sample.py': None}
            edit_paths = {'sample.py'}
            allow_unittest = False
            def sdk_tools(self, can_write=False): return []
        members = [('quality-engineer', 'verification'), ('software-engineer', 'implementation')]
        with patch.object(agents.Runner, 'run', side_effect=fake_run):
            asyncio.run(studio.run_team('example', 'software', 'gpt-4.1-mini', members, FakeProject()))
        self.assertEqual(order, ['software-engineer', 'quality-engineer', 'coordinator'])

    def test_read_only_reviewers_are_informed_that_tests_are_unavailable(self):
        seen = {}
        async def fake_run(agent, content, **kwargs):
            seen[agent.name] = agent.instructions
            return SimpleNamespace(final_output='done')
        class FakeProject:
            paths = {'sample.py': None}
            edit_paths = {'sample.py'}
            allow_unittest = True
            def sdk_tools(self, can_write=False): return []
        members = [('software-engineer', 'implementation'), ('quality-engineer', 'verification')]
        with patch.object(agents.Runner, 'run', side_effect=fake_run):
            asyncio.run(studio.run_team('example', 'software', 'gpt-4.1-mini', members, FakeProject()))
        self.assertIn('no edit, test, or command execution tool', seen['quality-engineer'])
        self.assertIn('run the enabled test tool', seen['software-engineer'])
        self.assertIn('never assert that tests ran or passed as fact', seen['coordinator'])

    def test_registered_community_skills_reach_specialists(self):
        seen = {}
        async def fake_run(agent, content, **kwargs):
            seen[agent.name] = agent.instructions
            return SimpleNamespace(final_output='done')
        members = studio.load_team('configs/community-review.json', 'software')
        with patch.object(agents.Runner, 'run', side_effect=fake_run):
            reports, result, error = asyncio.run(studio.run_team('example', 'software', 'gpt-4.1-mini', members))
        self.assertIsNone(error)
        self.assertIn('Diagnosing Bugs', seen['software-engineer'])
        self.assertIn('Verification Before Completion', seen['quality-engineer'])
        self.assertIn('Architecture Decision Records', seen['software-architect'])
        self.assertEqual(len(reports), 3)

    def test_heartbeat_reports_long_running_agent(self):
        async def delayed():
            await asyncio.sleep(0.04)
            return 'done'
        output = io.StringIO()
        with contextlib.redirect_stderr(output):
            result = asyncio.run(studio.run_with_progress('reviewer', delayed, interval=0.01))
        self.assertEqual(result, 'done')
        self.assertIn('[reviewer] Still running', output.getvalue())
        self.assertIn('[reviewer] Completed', output.getvalue())
