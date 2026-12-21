#!/usr/bin/env python3
"""Check that a release tag matches this checkout's declared version."""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = r'(?:0|[1-9][0-9]*|[0-9A-Za-z-]*[A-Za-z-][0-9A-Za-z-]*)'
VERSION_PATTERN = re.compile(rf'(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)(?:-{IDENTIFIER}(?:\.{IDENTIFIER})*)?')


def validate(version, tag):
    """Accept SemVer core and optional prerelease identifiers, without build metadata."""
    if not VERSION_PATTERN.fullmatch(version):
        raise ValueError('VERSION must be a semantic version without build metadata.')
    if tag != f'v{version}':
        raise ValueError('Tag must equal v followed by VERSION.')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tag', required=True, help='Proposed existing release tag, such as v0.1.0')
    args = parser.parse_args(argv)
    try:
        version = (ROOT / 'VERSION').read_text(encoding='utf-8').strip()
        validate(version, args.tag)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f'Release check failed: {exc}', file=sys.stderr)
        return 1
    print(f'Version and tag agree: {args.tag}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
