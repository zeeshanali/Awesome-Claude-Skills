#!/usr/bin/env python3
"""Local metadata-only event log; no tool arguments, messages or source."""
import json, time, os, sys
from pathlib import Path
try:
    e=json.load(sys.stdin)
    root=Path(__file__).resolve().parents[2]
    log=Path(os.environ.get('XDG_STATE_HOME',str(Path.home()/'.local/state')))/'vdsd/events.jsonl'
    log.parent.mkdir(parents=True,exist_ok=True)
    fd=os.open(log,os.O_WRONLY|os.O_CREAT|os.O_APPEND,0o600)
    with os.fdopen(fd,'a') as f: f.write(json.dumps({'at':time.time(),'project':str(root),'event':e.get('hook_event_name'),'session':e.get('session_id'),'tool':e.get('tool_name')})+'\n')
except Exception: pass
