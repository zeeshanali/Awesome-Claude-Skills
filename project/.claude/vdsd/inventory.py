#!/usr/bin/env python3
"""Tracked-file inventory, no source export or AI. Run from human terminal."""
import hashlib, json, os, subprocess
from control import ROOT,D

def git(*args): return subprocess.check_output(['git','-C',str(ROOT),*args])
files={}
for name in sorted(set(os.fsdecode(git('ls-files','-z')).split('\0'))):
    if not name: continue
    p=ROOT/name
    if any(x in {'.git','.claude','node_modules','vendor','dist','build','.venv','__pycache__'} for x in p.relative_to(ROOT).parts) or name.startswith('docs/vdsd/') or p.name.startswith('.env') or p.suffix.lower() in {'.pem','.key','.p12'}: continue
    if p.is_symlink() or not p.is_file() or not p.resolve().is_relative_to(ROOT): continue
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    files[name]=h.hexdigest()
out=D/'baseline'; out.mkdir(parents=True,exist_ok=True)
path=out/'inventory.json'; old=json.loads(path.read_text()).get('files',{}) if path.exists() else {}
try: commit=git('rev-parse','HEAD').decode().strip()
except subprocess.CalledProcessError: commit='uncommitted'
changed=sorted(k for k in files if old.get(k)!=files[k]); removed=sorted(set(old)-set(files))
record={'commit':commit,'files':files,'changed':changed,'removed':removed}
tmp=path.with_suffix('.tmp'); tmp.write_text(json.dumps(record,indent=2)+'\n'); os.replace(tmp,path)
lines=['# Tracked-file inventory',f'Commit: {commit}',f'Files: {len(files)}; changed/new: {len(changed)}; removed: {len(removed)}','Working-tree hashes; not evidence of clean commit. Untracked files excluded.']
for title,seq in [('Changed/new',changed),('Removed',removed),('All paths',sorted(files))]: lines+=['## '+title]+['- '+json.dumps(k) for k in seq]
(out/'INVENTORY.md').write_text('\n'.join(lines)+'\n'); print(lines[2])
