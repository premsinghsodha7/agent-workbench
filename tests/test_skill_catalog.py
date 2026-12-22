"""Keep first-party skills discoverable and their documented paths valid."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SkillCatalogTest(unittest.TestCase):
    def test_first_party_skills_have_discoverable_metadata_and_catalog_links(self):
        catalog = (ROOT / 'skills' / 'README.md').read_text(encoding='utf-8')
        skill_files = sorted((ROOT / 'skills').glob('*/SKILL.md'))
        self.assertTrue(skill_files, 'No first-party skill files found')
        for path in skill_files:
            with self.subTest(skill=path.parent.name):
                name = path.parent.name
                self.assertRegex(name, r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
                self.assertLessEqual(len(name), 64)
                text = path.read_text(encoding='utf-8')
                match = re.match(r'^---\nname: ([^\n]+)\ndescription: ([^\n]+)\n---\n', text)
                self.assertIsNotNone(match, f'Invalid frontmatter in {path}')
                self.assertEqual(match.group(1), name)
                self.assertTrue(match.group(2).strip())
                self.assertLessEqual(len(match.group(2)), 1024)
                self.assertIn(f']({name}/SKILL.md)', catalog)


if __name__ == '__main__':
    unittest.main()
