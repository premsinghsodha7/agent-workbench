"""Regression tests for relative links in the documentation checker."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class MarkdownLinkCheckTest(unittest.TestCase):
    def run_checker(self, link):
        with tempfile.TemporaryDirectory(prefix='markdown-link-check-', dir=ROOT) as temp:
            directory = Path(temp)
            (directory / 'design notes.md').write_text('# Design notes\n', encoding='utf-8')
            (directory / 'design+notes.md').write_text('# Design notes\n', encoding='utf-8')
            (directory / 'design?notes.md').write_text('# Design notes\n', encoding='utf-8')
            (directory / 'index.md').write_text(f'[Notes]({link})\n', encoding='utf-8')
            return subprocess.run([sys.executable, str(ROOT / 'scripts/check.py')],
                                  cwd=ROOT, capture_output=True, text=True, check=False)

    def test_encoded_space_in_local_link_resolves(self):
        result = self.run_checker('design%20notes.md')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_literal_plus_in_path_is_preserved(self):
        result = self.run_checker('design+notes.md')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_encoded_plus_in_path_resolves(self):
        result = self.run_checker('design%2Bnotes.md')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_query_and_fragment_are_not_part_of_filesystem_path(self):
        result = self.run_checker('design%20notes.md?view=1#details')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_encoded_question_mark_remains_in_filename(self):
        result = self.run_checker('design%3Fnotes.md')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_encoded_leading_slash_does_not_bypass_missing_link_check(self):
        result = self.run_checker('%2Fdefinitely-missing-workbench-file.md')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Broken link', result.stdout)

    def test_missing_local_link_is_rejected(self):
        result = self.run_checker('missing%20notes.md')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Broken link', result.stdout)
