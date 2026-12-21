#!/usr/bin/env python3
"""Search pinned upstream skill paths; this never downloads or installs skills."""
import argparse
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]


def search(catalog, query='', source=None):
    needle = query.casefold()
    for source_name, info in catalog['sources'].items():
        if source and source_name != source:
            continue
        for path in info['paths']:
            if needle in path.casefold():
                url = f"https://github.com/{info['repository']}/blob/{info['commit']}/{quote(path, safe='/')}"
                yield source_name, path, url


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query', nargs='?', default='', help='case-insensitive path substring')
    parser.add_argument('--source', choices=('matt', 'superpowers', 'awesome'))
    parser.add_argument('--limit', type=int, default=20, help='maximum results (default 20)')
    args = parser.parse_args()
    if not 1 <= args.limit <= 200:
        parser.error('--limit must be between 1 and 200')
    catalog = json.loads((ROOT / 'catalogs/community-skills.json').read_text(encoding='utf-8'))
    count = 0
    for source, path, url in search(catalog, args.query, args.source):
        if count >= args.limit:
            break
        print(f'{source}: {path}\n  {url}')
        count += 1
    if not count:
        print('No matching skill paths in the pinned index.')
    else:
        print(f'\nShowing {count} result(s). Paths are an unreviewed upstream index; no skill was installed.')

if __name__ == '__main__':
    main()
