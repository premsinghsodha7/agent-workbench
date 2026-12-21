#!/usr/bin/env python3
"""Record minimal run labels or summarize an explicitly supplied local history."""
import argparse
import json
import os
import stat
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

OUTCOMES = ('complete', 'blocked', 'failed')
VERIFICATIONS = ('passed', 'failed', 'not-run')
ISSUES = ('none', 'missing-context', 'test-failure', 'tool-permission', 'other')
MAX_HISTORY_BYTES = 1024 * 1024
FIELDS = {'timestamp', 'outcome', 'verification', 'issue'}


def validate(record):
    if not isinstance(record, dict) or set(record) != FIELDS:
        raise ValueError('Each record must contain exactly timestamp, outcome, verification, and issue.')
    if not isinstance(record['timestamp'], str):
        raise ValueError('Invalid timestamp.')
    try:
        timestamp = datetime.fromisoformat(record['timestamp'].replace('Z', '+00:00'))
    except ValueError as exc:
        raise ValueError('Invalid timestamp.') from exc
    if timestamp.tzinfo is None or timestamp.utcoffset() is None:
        raise ValueError('Timestamp must include a timezone.')
    if record['outcome'] not in OUTCOMES or record['verification'] not in VERIFICATIONS or record['issue'] not in ISSUES:
        raise ValueError('Invalid record label.')
    return record


def require_posix_flags():
    if not hasattr(os, 'O_NOFOLLOW') or not hasattr(os, 'O_NONBLOCK'):
        raise OSError('Learning history requires macOS or Linux.')


def record(path, outcome, verification, issue):
    require_posix_flags()
    entry = validate({'timestamp': datetime.now(timezone.utc).isoformat(), 'outcome': outcome,
                      'verification': verification, 'issue': issue})
    flags = os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK
    fd = os.open(path, flags, 0o600)
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise ValueError('History must be a regular file with one hard link.')
        if info.st_mode & 0o077:
            raise ValueError('History file must not be accessible to group or others.')
        if info.st_size and os.pread(fd, 1, info.st_size - 1) != b'\n':
            raise ValueError('History must end with a newline before appending.')
        data = (json.dumps(entry, separators=(',', ':')) + '\n').encode('utf-8')
        if info.st_size + len(data) > MAX_HISTORY_BYTES:
            raise ValueError('History would exceed 1 MiB.')
        if os.write(fd, data) != len(data):
            raise OSError('Could not write the complete record; inspect the history file.')
    finally:
        os.close(fd)


def load_history(path):
    require_posix_flags()
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise ValueError('History must be a regular file with one hard link.')
        with os.fdopen(fd, 'rb', closefd=False) as stream:
            data = stream.read(MAX_HISTORY_BYTES + 1)
    finally:
        os.close(fd)
    if len(data) > MAX_HISTORY_BYTES:
        raise ValueError('History exceeds 1 MiB.')
    records = []
    for number, line in enumerate(data.decode('utf-8').splitlines(), 1):
        if not line.strip():
            continue
        try:
            records.append(validate(json.loads(line)))
        except (ValueError, TypeError, RecursionError) as exc:
            raise ValueError(f'Invalid record on line {number}.') from exc
    return records


def summarize(records):
    counts = {field: Counter(record[field] for record in records) for field in ('outcome', 'verification', 'issue')}
    suggestions = []
    if counts['issue']['missing-context']:
        suggestions.append('Review task briefs for missing inputs and acceptance criteria.')
    if counts['issue']['tool-permission']:
        suggestions.append('Clarify tool permissions and approval boundaries before starting.')
    if counts['issue']['test-failure'] or counts['verification']['failed']:
        suggestions.append('Investigate failed checks and reproduce failures before changing the workflow.')
    if counts['verification']['not-run']:
        suggestions.append('Identify appropriate verification and record why any checks were skipped.')
    if not suggestions and records:
        suggestions.append('Review representative evidence before changing the workflow; labels alone are not proof.')
    return counts, suggestions


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    add = sub.add_parser('record', help='Append one user-supplied set of labels')
    add.add_argument('--file', required=True, help='Explicit local history file')
    add.add_argument('--outcome', choices=OUTCOMES, required=True)
    add.add_argument('--verification', choices=VERIFICATIONS, required=True)
    add.add_argument('--issue', choices=ISSUES, default='none')
    report = sub.add_parser('analyze', help='Summarize a local label history without changing it')
    report.add_argument('--file', required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == 'record':
            record(args.file, args.outcome, args.verification, args.issue)
            print('Recorded one set of labels. No task content was recorded.')
        else:
            records = load_history(args.file)
            counts, suggestions = summarize(records)
            print(f'Records: {len(records)}')
            for field in ('outcome', 'verification', 'issue'):
                print(f"{field}: " + (', '.join(f'{key}={value}' for key, value in sorted(counts[field].items())) or 'none'))
            print('Suggestions:')
            for suggestion in suggestions:
                print(f'- {suggestion}')
            if not records:
                print('- No records to summarize.')
            print('Suggestions are heuristics based on user-supplied labels; review evidence before acting.')
    except (OSError, UnicodeError, ValueError, TypeError) as exc:
        print(f'Learning review stopped: {exc}', file=sys.stderr)
        return 1
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
