#!/usr/bin/env python3
"""Preview or copy a verified snapshot of existing skills; never execute skill scripts."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
import sys

CORE = ['systematic-debugging', 'verification-before-completion',
        'receiving-code-review', 'requesting-code-review',
        'test-driven-development', 'karpathy-guidelines',
        'api-design', 'database-migrations', 'error-handling',
        'frontend-design', 'accessibility', 'git-master']


def checked_files(folder, expected):
    actual = {p.relative_to(folder).as_posix(): p for p in folder.rglob('*') if p.is_file()}
    if set(actual) != set(expected):
        raise ValueError(f'File list mismatch: {folder.name}')
    for name, digest in expected.items():
        relative = PurePosixPath(name)
        if relative.is_absolute() or '..' in relative.parts:
            raise ValueError('Unsafe manifest path')
        path = actual[name]
        if path.is_symlink() or any(p.is_symlink() for p in path.parents if p != folder.parent):
            raise ValueError(f'Symlink not allowed: {name}')
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f'Hash mismatch: {folder.name}/{name}')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--all', action='store_true', help='Select all 108 snapshot skills')
    group.add_argument('--skills', nargs='+', help='Select explicit skill directory names')
    parser.add_argument('--dest', type=Path, default=Path.home()/'.agents'/'skills')
    parser.add_argument('--apply', action='store_true', help='Copy missing skill folders')
    parser.add_argument('--verify', action='store_true', help='Verify selected installed folders')
    args = parser.parse_args(argv)
    if args.apply and args.verify:
        parser.error('--apply and --verify cannot be combined')
    root = Path(__file__).resolve().parent
    manifest = json.loads((root/'manifest.json').read_text(encoding='utf-8'))
    entries = {x['name']: x for x in manifest['skills']}
    names = sorted(entries) if args.all else args.skills or CORE
    unknown = set(names)-set(entries)
    if unknown:
        raise ValueError(f'Unknown skill names: {sorted(unknown)}')
    dest = args.dest.expanduser().resolve()
    if dest == (root/'skills').resolve():
        raise ValueError('Destination must differ from the bundle source')
    missing = changed = skipped = copied = 0
    for name in dict.fromkeys(names):
        entry = entries[name]
        src = root/'skills'/name
        checked_files(src, entry['files'])
        target = dest/name
        if args.verify:
            if not target.is_dir():
                print(f'MISSING {name}'); missing += 1
            else:
                try:
                    checked_files(target, entry['files'])
                except ValueError as exc:
                    print(f'DIFFERENT {name}: {exc}'); changed += 1
                else:
                    print(f'OK {name}')
        elif target.exists():
            print(f'SKIP existing {name} (unchanged)'); skipped += 1
        elif args.apply:
            dest.mkdir(parents=True, exist_ok=True)
            shutil.copytree(src, target)
            print(f'COPIED {name}'); copied += 1
        else:
            print(f'PLAN copy {name} -> {target}')
    print(f'Selected={len(set(names))} copied={copied} skipped={skipped} missing={missing} different={changed}')
    if not args.apply and not args.verify:
        print('Preview only. Inspect SKILL.md/scripts, then repeat with --apply.')
    if args.apply:
        print('No scripts executed. Existing folders were not overwritten. Confirm discovery in Codex /skills.')
    return 1 if missing or changed else 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        sys.exit(2)
