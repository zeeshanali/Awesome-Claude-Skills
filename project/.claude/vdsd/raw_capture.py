#!/usr/bin/env python3
"""Store original text from stdin without invoking any AI."""
import argparse, datetime, re, sys, uuid
from control import D,A
p=argparse.ArgumentParser(); p.add_argument('idea'); a=p.parse_args()
if not re.fullmatch(r'IDEA-[A-Za-z0-9_-]+',a.idea): p.error('Invalid idea ID')
folder=D/'ideas'/a.idea/'captures'
if not folder.is_dir() or folder.is_symlink() or not folder.resolve().is_relative_to(D.resolve()): p.error('Start idea and save first capture via Claude, or create capture directory manually after checking STATE.md')
text=sys.stdin.buffer.read()
if not text.strip(): p.error('Empty capture')
A.unlink(missing_ok=True)
name='CAP-'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S')+'-'+uuid.uuid4().hex[:12]+'.md'
with (folder/name).open('xb') as f: f.write(text)
print(name,'saved; approval invalidated. Reopen/consolidate before planning.')
