#!/usr/bin/env python3
"""Human terminal approval bound to current planning files and raw captures."""
import argparse, hashlib, json, os, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
D = ROOT / 'docs/vdsd'
A = Path(__file__).resolve().parent / 'approval.json'
FILES = ('SCOPE.md', 'PLAN.md', 'REQUIREMENTS.md', 'REVIEW.md')

def digest():
    paths = [D / name for name in FILES] + sorted((D / 'ideas').glob('*/captures/*.md'))
    result = {}
    for path in paths:
        if path.is_symlink() or not path.resolve().is_relative_to(D.resolve()):
            raise ValueError('unsafe approval path')
        result[str(path.relative_to(D))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result

def approved():
    try:
        data = json.loads(A.read_text())
        return data['schema'] == 1 and data['digest'] == digest()
    except (OSError, ValueError, KeyError, TypeError):
        return False

def main():
    p = argparse.ArgumentParser(); p.add_argument('command', choices=['status','lock','approve']); args = p.parse_args()
    if args.command == 'status':
        print('APPROVED' if approved() else 'LOCKED'); return
    if args.command == 'lock':
        A.unlink(missing_ok=True); print('LOCKED'); return
    if not sys.stdin.isatty(): p.error('Interactive human terminal required')
    before = digest()
    if 'Status: READY' not in (D/'REVIEW.md').read_text().splitlines():
        p.error('Review must contain exact line Status: READY after critical findings are resolved.')
    print('Review these files personally before approval:', ', '.join(FILES))
    if input('Approve this exact snapshot? Type APPROVE: ') != 'APPROVE': p.error('Not approved')
    if before != digest(): p.error('Files changed during approval')
    fd, path = tempfile.mkstemp(dir=A.parent, prefix='.approval-')
    try:
        with os.fdopen(fd,'w') as f: json.dump({'schema':1,'digest':before}, f, indent=2)
        os.replace(path,A)
    finally:
        Path(path).unlink(missing_ok=True)
    print('APPROVED')
if __name__ == '__main__': main()
