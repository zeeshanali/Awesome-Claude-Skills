#!/usr/bin/env python3
"""Human-controlled, bounded VDSD Stop hook. Linux/Python 3.9+; no inference calls."""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import sys
import time
from contextlib import contextmanager

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
STATE = HERE / 'auto-continue-state.json'
LOCK = HERE / 'auto-continue-state.lock'
CHECKPOINT = ROOT / 'docs/vdsd/CHECKPOINT.md'
APPROVAL = HERE / 'approval.json'
MARKERS = {'VDSD_AUTO_CONTINUE', 'VDSD_AUTO_DONE', 'VDSD_AUTO_BLOCKED'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def approval():
    # Reuse the existing VDSD 3.2 validation, never create an approval.
    from control import approved
    return sha(APPROVAL) if approved() and APPROVAL.is_file() else None


@contextmanager
def locked():
    with LOCK.open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def read():
    if not STATE.exists():
        return {'active': False, 'reason': 'not armed'}
    return json.loads(STATE.read_text())


def save(s):
    tmp = STATE.with_suffix('.tmp')
    with tmp.open('w') as f:
        os.chmod(tmp, 0o600)
        json.dump(s, f, indent=2)
        f.write('\n')
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, STATE)


def stop(s, why):
    s.update(active=False, reason=why, stopped_at=time.time())
    save(s)


def handle(e):
    with locked():
        s = read()
        if not s.get('active'):
            return
        sid = e.get('session_id')
        if s.get('session') and s['session'] != sid:
            return
        if time.time() >= s['expires_at']:
            stop(s, 'time limit reached'); return
        if approval() != s['approval_sha']:
            stop(s, 'approval missing or changed'); return
        event = e.get('hook_event_name')
        if event in ('StopFailure', 'SessionEnd'):
            if s.get('session') == sid and sid:
                stop(s, event + ': ' + str(e.get('error', ''))[:80])
            return
        if event != 'Stop' or not isinstance(sid, str) or not sid:
            return
        text = e.get('last_assistant_message')
        marker = text.strip().splitlines()[-1].strip() if isinstance(text, str) and text.strip() else ''
        if marker not in MARKERS:
            if s.get('session') == sid:
                stop(s, 'turn ended without explicit continuation marker')
            return
        s['session'] = sid
        if marker != 'VDSD_AUTO_CONTINUE':
            stop(s, marker); return
        if e.get('background_tasks') or e.get('session_crons'):
            stop(s, 'background work or scheduled tasks present; no duplicate continuation'); return
        if s['continuations'] >= s['max_continuations']:
            stop(s, 'continuation limit reached'); return
        current = sha(CHECKPOINT)
        if not current or current == s['checkpoint_sha']:
            stop(s, 'no changed checkpoint; avoiding repeated loop'); return
        s.update(checkpoint_sha=current, continuations=s['continuations']+1,
                 reason='continued after changed checkpoint')
        save(s)
        print(json.dumps({'decision': 'block', 'reason':
            'VDSD approved auto-continue: read CHECKPOINT.md and continue only the next approved unfinished task. '
            'Follow the auto-continue skill; verify progress and checkpoint. Stop for blockers or completion. '
            'No new scope, no extra agents or bypassing permissions. '
            f"Continuation {s['continuations']} of {s['max_continuations']}."}))


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('arm'); a.add_argument('--minutes', type=int, default=60); a.add_argument('--max-continuations', type=int, default=5)
    for c in ('status','stop','hook'): sub.add_parser(c)
    args = p.parse_args()
    if args.cmd == 'hook':
        try:
            handle(json.load(sys.stdin))
        except Exception as exc:
            # Fail closed for continuation; do not create a new model turn on an error.
            print('VDSD auto-continue skipped: ' + type(exc).__name__, file=sys.stderr)
        return
    with locked():
        s = read()
        if args.cmd == 'stop':
            stop(s, 'human stopped'); print('Disarmed. Interrupt current turn in Claude if needed.'); return
        if args.cmd == 'status':
            if s.get('active') and (time.time() >= s['expires_at'] or approval() != s['approval_sha']):
                stop(s, 'time limit or approval invalidated')
            print(json.dumps(s, indent=2)); return
        if not 1 <= args.minutes <= 480 or not 1 <= args.max_continuations <= 30:
            p.error('Allowed: 1–480 minutes, 1–30 continuations')
        digest = approval()
        if not digest:
            p.error('VDSD approval missing or invalid. Review and approve using existing control.py first.')
        if not sys.stdin.isatty() or input('Arm only this approved iteration? Type AUTO: ') != 'AUTO':
            p.error('Human confirmation required')
        if approval() != digest:
            p.error('Approval changed while confirming')
        save({'active': True, 'session': None, 'approval_sha': digest, 'expires_at': time.time()+args.minutes*60,
              'max_continuations': args.max_continuations, 'continuations': 0, 'checkpoint_sha': sha(CHECKPOINT), 'reason': 'armed'})
        print('Armed. Invoke /auto-continue in the intended project session. Do not use concurrent sessions for this iteration.')


if __name__ == '__main__':
    main()
