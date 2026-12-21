#!/usr/bin/env python3
"""Preview or install first-party Workbench skills into a supported agent project."""
import argparse
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'skills'
HOST_DIRS = {'codex': '.agents', 'antigravity': '.agents', 'claude': '.claude', 'gemini': '.gemini'}


def available_skills():
    return sorted(p.name for p in SKILLS.iterdir() if p.is_dir() and not p.is_symlink() and not (p / 'SKILL.md').is_symlink() and (p / 'SKILL.md').is_file())


def plan_install(target, names, host='codex'):
    """Validate every destination before creating anything."""
    if host not in HOST_DIRS:
        raise ValueError(f'Unsupported host: {host}')
    target = Path(target)
    if target.is_symlink() or not target.is_dir():
        raise ValueError('Target must be an existing, non-symlink directory.')
    target = target.resolve()
    known = set(available_skills())
    if not names or len(set(names)) != len(names):
        raise ValueError('Choose at least one skill; do not repeat skill names.')
    for name in names:
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or name not in known:
            raise ValueError(f'Unknown or invalid skill: {name}')
    agents_dir = target / HOST_DIRS[host]
    skills_dir = agents_dir / 'skills'
    for path in (agents_dir, skills_dir):
        if path.is_symlink() or (path.exists() and not path.is_dir()):
            raise ValueError(f'Destination must be a real directory: {path}')
    destinations = [skills_dir / name for name in names]
    for path in destinations:
        if path.exists() or path.is_symlink():
            raise ValueError(f'Destination already exists; no files changed: {path}')
    return skills_dir, destinations


def install(target, names, apply=False, host='codex'):
    skills_dir, destinations = plan_install(target, names, host=host)
    if not apply:
        return destinations
    skills_dir.mkdir(parents=True, exist_ok=True)
    # Do not overwrite or clean up existing content. If a write fails, report it;
    # the user can inspect any partial result before retrying.
    for name, destination in zip(names, destinations):
        destination.mkdir()
        shutil.copyfile(SKILLS / name / 'SKILL.md', destination / 'SKILL.md')
        shutil.copyfile(ROOT / 'LICENSE', destination / 'LICENSE')
    return destinations


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--list', action='store_true', help='List first-party skills available for installation')
    parser.add_argument('--target', help='Existing project directory')
    parser.add_argument('--host', choices=tuple(HOST_DIRS), default='codex', help='Agent host (default: codex)')
    parser.add_argument('--skill', action='append', default=[], help='First-party skill name; repeat to select several')
    parser.add_argument('--all', action='store_true', help='Select every first-party skill')
    parser.add_argument('--apply', action='store_true', help='Write files; otherwise only preview')
    args = parser.parse_args(argv)
    if args.list:
        if args.target or args.skill or args.all or args.apply:
            parser.error('--list cannot be combined with installation options')
        print('\n'.join(available_skills()))
        return 0
    if not args.target or (not args.all and not args.skill) or (args.all and args.skill):
        parser.error('Provide --target and either --all or one or more --skill options')
    names = available_skills() if args.all else args.skill
    try:
        destinations = install(args.target, names, apply=args.apply, host=args.host)
    except (ValueError, OSError) as exc:
        print(f'Installation stopped: {exc}', file=sys.stderr)
        return 1
    for path in destinations:
        print(path)
    print('Installed.' if args.apply else 'Preview only; no files changed. Add --apply to install.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
