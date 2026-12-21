"""Check version/tag mismatches and malformed releases fail closed."""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('check_release', ROOT / 'scripts/check_release.py')
release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)


class ReleaseVersionTest(unittest.TestCase):
    def test_repository_version_matches_its_release_tag(self):
        version = (ROOT / 'VERSION').read_text(encoding='utf-8').strip()
        release.validate(version, 'v' + version)

    def test_valid_versions_and_prereleases(self):
        for version in ('0.1.0', '1.12.3', '0.1.0-rc.1', '2.0.0-alpha-1'):
            with self.subTest(version=version):
                release.validate(version, 'v' + version)

    def test_invalid_versions_and_mismatched_tags_fail(self):
        for version, tag in [('01.0.0', 'v01.0.0'), ('1.2', 'v1.2'),
                             ('1.2.3-01', 'v1.2.3-01'), ('1.2.3+build', 'v1.2.3+build'),
                             ('1.2.3', 'v1.2.4'), ('1.2.3', '1.2.3')]:
            with self.subTest(version=version, tag=tag), self.assertRaises(ValueError):
                release.validate(version, tag)
