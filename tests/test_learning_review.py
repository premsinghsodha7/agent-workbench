import importlib.util
import json
import os
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('learning_review', ROOT / 'scripts/learning_review.py')
review = importlib.util.module_from_spec(spec)
spec.loader.exec_module(review)

class LearningReviewTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.history = self.root / 'history.jsonl'

    def test_record_and_analyze_minimal_labels(self):
        review.record(self.history, 'blocked', 'not-run', 'missing-context')
        entries = review.load_history(self.history)
        self.assertEqual(len(entries), 1)
        self.assertEqual(set(entries[0]), review.FIELDS)
        self.assertEqual(self.history.stat().st_mode & 0o777, 0o600)
        counts, suggestions = review.summarize(entries)
        self.assertEqual(counts['issue']['missing-context'], 1)
        self.assertTrue(any('task briefs' in s for s in suggestions))
        self.assertTrue(any('verification' in s for s in suggestions))

    def test_rejects_append_without_final_newline_without_modifying_history(self):
        review.record(self.history, 'complete', 'passed', 'none')
        original = self.history.read_bytes().rstrip(b'\n')
        self.history.write_bytes(original)
        self.assertEqual(len(review.load_history(self.history)), 1)
        with self.assertRaisesRegex(ValueError, 'end with a newline'):
            review.record(self.history, 'blocked', 'not-run', 'other')
        self.assertEqual(self.history.read_bytes(), original)
        self.history.write_bytes(original + b'\n')
        review.record(self.history, 'blocked', 'not-run', 'other')
        self.assertEqual(len(review.load_history(self.history)), 2)

    def test_rejects_unexpected_data_and_does_not_echo_it(self):
        self.history.write_text(json.dumps({'task': 'private sample'}) + '\n')
        with self.assertRaises(ValueError) as exc:
            review.load_history(self.history)
        self.assertNotIn('private sample', str(exc.exception))

    def test_symlink_and_open_permissions_are_rejected(self):
        target = self.root / 'elsewhere'
        target.write_text('do not modify')
        self.history.symlink_to(target)
        with self.assertRaises(OSError):
            review.record(self.history, 'complete', 'passed', 'none')
        self.assertEqual(target.read_text(), 'do not modify')
        self.history.unlink()
        self.history.write_text('')
        self.history.chmod(0o644)
        with self.assertRaises(ValueError):
            review.record(self.history, 'complete', 'passed', 'none')
        self.assertEqual(self.history.read_text(), '')

    def test_rejects_oversized_history(self):
        self.history.write_bytes(b'x' * (review.MAX_HISTORY_BYTES + 1))
        with self.assertRaises(ValueError):
            review.load_history(self.history)

    def test_empty_history_does_not_invent_findings(self):
        counts, suggestions = review.summarize([])
        self.assertEqual(sum(counts['outcome'].values()), 0)
        self.assertEqual(suggestions, [])

    def test_studio_opt_in_records_only_execution_labels(self):
        import contextlib
        import io
        import studio
        from unittest.mock import patch
        async def successful_team(*args, **kwargs):
            return ['## example'], 'done', None
        secret_task = 'private sample task text'
        args = ['studio.py', '--learning-history', str(self.history), secret_task]
        with patch('sys.argv', args), patch.dict('os.environ', {'OPENAI_API_KEY': 'synthetic'}), patch.object(studio, 'run_team', successful_team), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(studio.main(), 0)
        entries = review.load_history(self.history)
        self.assertEqual(entries[0]['outcome'], 'complete')
        self.assertEqual(entries[0]['verification'], 'not-run')
        self.assertNotIn(secret_task, self.history.read_text())
        self.assertNotIn('synthetic', self.history.read_text())

    def test_dry_run_does_not_record(self):
        import contextlib
        import io
        import studio
        from unittest.mock import patch
        with patch('sys.argv', ['studio.py', '--dry-run', '--learning-history', str(self.history), 'example']), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(studio.main(), 0)
        self.assertFalse(self.history.exists())

    def test_invalid_labels_are_not_written(self):
        with self.assertRaises(ValueError):
            review.record(self.history, 'invented', 'passed', 'none')
        self.assertFalse(self.history.exists())

    def test_studio_records_failed_gate_and_fails_closed(self):
        import contextlib
        import io
        import studio
        from unittest.mock import patch
        async def successful_team(*args, **kwargs):
            return ['## example'], 'done', None
        (self.root / 'allowed.txt').write_text('sample')
        args = ['studio.py', '--project', str(self.root), '--allow-file', 'allowed.txt',
                '--allow-unittest', '--require-unittest-pass', '--learning-history', str(self.history), 'example']
        with patch('sys.argv', args), patch.dict('os.environ', {'OPENAI_API_KEY': 'synthetic'}), patch.object(studio, 'run_team', successful_team), patch.object(studio.ProjectFiles, 'run_unittest', return_value='exit_code=1\nRan 1 test in 0.1s\nFAILED'), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(studio.main(), 1)
        entry = review.load_history(self.history)[0]
        self.assertEqual((entry['outcome'], entry['verification'], entry['issue']), ('failed', 'failed', 'test-failure'))

    def test_invalid_history_fails_studio_without_overwrite(self):
        import contextlib
        import io
        import studio
        from unittest.mock import patch
        async def successful_team(*args, **kwargs):
            return ['## example'], 'done', None
        self.history.write_text('keep me')
        self.history.chmod(0o644)
        args = ['studio.py', '--learning-history', str(self.history), 'example']
        with patch('sys.argv', args), patch.dict('os.environ', {'OPENAI_API_KEY': 'synthetic'}), patch.object(studio, 'run_team', successful_team), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(studio.main(), 1)
        self.assertEqual(self.history.read_text(), 'keep me')
