#!/usr/bin/env python3
"""Install into a project. Preserve custom files, docs and normal permissions."""
import argparse, datetime, json, os, shutil, tempfile, hashlib
from pathlib import Path
SRC=Path(__file__).resolve().parent/'project'
BLOCK_START='<!-- VDSD managed start -->'
BLOCK_END='<!-- VDSD managed end -->'
def atomic(path,text):
    fd,tmp=tempfile.mkstemp(dir=path.parent,prefix='.vdsd-')
    try:
        with os.fdopen(fd,'w') as f: f.write(text)
        if path.exists(): os.chmod(tmp,path.stat().st_mode & 0o777)
        os.replace(tmp,path)
    finally: Path(tmp).unlink(missing_ok=True)
def main():
    p=argparse.ArgumentParser(); p.add_argument('project'); p.add_argument('--check',action='store_true',help='preflight only'); p.add_argument('--upgrade-known',action='store_true',help='replace only exact known release files, with backups'); a=p.parse_args()
    root=Path(a.project).expanduser().resolve()
    if not root.is_dir(): p.error('Create project directory first')
    if root==SRC.parent or root.is_relative_to(SRC.parent): p.error('Install into your application, not the VDSD distribution')
    settings=root/'.claude/settings.json'; claude=root/'CLAUDE.md'; ignore=root/'.gitignore'
    paths=[(f,root/f.relative_to(SRC)) for f in SRC.rglob('*') if f.is_file() and f.name!='CLAUDE.append.md' and '__pycache__' not in f.parts and f.suffix!='.pyc']
    for path in [settings,claude,ignore,*[b for a,b in paths]]:
        if path.resolve()!=path or (path.exists() and not path.is_file()): p.error('Unsafe path: '+str(path))
    known=json.loads((SRC.parent/'migration_manifest.json').read_text())
    replacements=[]; conflicts=[]
    for source,target in paths:
        if not target.exists() or target.is_relative_to(root/'docs/vdsd') or source.read_bytes()==target.read_bytes(): continue
        if a.upgrade_known and hashlib.sha256(target.read_bytes()).hexdigest() in known['files'].get(str(source.relative_to(SRC)),[]): replacements.append((source,target))
        else: conflicts.append(str(target))
    if conflicts: p.error('Conflicting installed files; no changes made. Review manually:\n'+'\n'.join(conflicts))
    config=json.loads(settings.read_text()) if settings.exists() else {}
    hooks=config.setdefault('hooks',{})
    def hook(event,script,extra=''):
        command=f'python3 "$CLAUDE_PROJECT_DIR/.claude/vdsd/{script}"'+extra
        entry={'hooks':[{'type':'command','command':command,'timeout':10}]}
        arr=hooks.setdefault(event,[])
        if not any(h.get('command')==command for item in arr for h in item.get('hooks',[])): arr.append(entry)
    hook('PreToolUse','guard.py')
    for ev in ('Stop','StopFailure','SessionEnd'): hook(ev,'auto_continue.py',' hook')
    for ev in ('PostToolUse','Stop','StopFailure','SessionEnd','SessionStart'): hook(ev,'event.py')
    old=claude.read_text() if claude.exists() else ''
    if a.upgrade_known:
        for previous in known['instruction_blocks']: old=old.replace(previous,'')
    block=BLOCK_START+'\n'+(SRC/'CLAUDE.append.md').read_text()+BLOCK_END
    if BLOCK_START in old and block not in old: p.error('Existing managed CLAUDE.md block differs; reconcile manually')
    if BLOCK_START not in old and ('## VDSD 3.0' in old or '## VDSD 3.1' in old or '## VDSD 3.2' in old): p.error('Legacy VDSD instructions found; use manual migration guide')
    newclaude=old if block in old else old.rstrip()+'\n\n'+block+'\n'
    rules=['.claude/vdsd/approval.json','.claude/vdsd/auto-continue-state*','.claude/vdsd/.approval-*','.claude/vdsd/__pycache__/','.claude/settings.local.json','.vdsd-backups/']
    oldignore=ignore.read_text() if ignore.exists() else ''
    newignore=oldignore
    for rule in rules:
        if rule not in newignore.splitlines(): newignore=newignore.rstrip()+'\n'+rule+'\n'
    if a.check: print(f'Preflight passed; {len(replacements)} known files eligible for replacement; no changes made.'); return
    stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f'); backup=root/'.vdsd-backups'/stamp
    for path,text in [(settings,json.dumps(config,indent=2)+'\n'),(claude,newclaude),(ignore,newignore)]:
        if path.exists() and path.read_text()==text: continue
        if path.exists():
            dest=backup/path.relative_to(root); dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(path,dest)
        path.parent.mkdir(parents=True,exist_ok=True); atomic(path,text)
    for source,target in replacements:
        dest=backup/target.relative_to(root); dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(target,dest); atomic(target,source.read_text())
    for source,target in paths:
        if not target.exists(): target.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(source,target)
    # Do not leave existing authorization armed after an installation.
    for name in ('approval.json','auto-continue-state.json'): (root/'.claude/vdsd'/name).unlink(missing_ok=True)
    print('Installed VDSD; LOCKED, auto-continue disarmed. Backups (if any):',backup)
if __name__=='__main__': main()
