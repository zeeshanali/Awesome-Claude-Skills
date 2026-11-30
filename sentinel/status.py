#!/usr/bin/env python3
"""Local event summary; optional connectivity check, never inference."""
import argparse, datetime, json, os, time, urllib.request, urllib.error
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument('--check-network',action='store_true'); args=p.parse_args()
if args.check_network:
    try:
        with urllib.request.urlopen('https://api.anthropic.com/',timeout=8) as response: print('Anthropic endpoint reachable:',response.status)
    except urllib.error.HTTPError as e: print('Anthropic endpoint reachable:',e.code)
    except Exception as e: print('Endpoint unavailable:',type(e).__name__)
    print('Connectivity only; not a quota check.')
log=Path(os.environ.get('VDSD_EVENTS',str(Path(os.environ.get('XDG_STATE_HOME',str(Path.home()/'.local/state')))/'vdsd/events.jsonl')))
latest={}
if log.exists():
    with log.open() as f:
        for line in f:
            try:
                e=json.loads(line); at=e.get('at')
                if at is None: at=datetime.datetime.fromisoformat(e['time']).timestamp()
                latest[(str(e.get('project')),str(e.get('session')))]=(at,e)
            except (ValueError,KeyError,TypeError): continue
for (project,session),(at,e) in sorted(latest.items()): print(project,session,e.get('event'),'last event age (seconds):',max(0,int(time.time()-at)))
if not latest: print('No local VDSD events recorded')
print('Last event is not proof of current activity. No inference requests.')
