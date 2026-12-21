import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('community_catalog', ROOT / 'scripts/community_catalog.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class CommunityCatalogTest(unittest.TestCase):
    def test_search_is_case_insensitive_and_source_scoped(self):
        catalog = json.loads((ROOT / 'catalogs/community-skills.json').read_text())
        results = list(module.search(catalog, 'VERIFICATION-BEFORE-COMPLETION', 'superpowers'))
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0][0], 'superpowers')
        self.assertIn(catalog['sources']['superpowers']['commit'], results[0][2])

    def test_no_matching_path(self):
        catalog = {'sources': {'example': {'repository': 'org/repo', 'commit': 'abc', 'paths': ['skills/one/SKILL.md']}}}
        self.assertEqual(list(module.search(catalog, 'not-present')), [])
