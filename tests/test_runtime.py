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
