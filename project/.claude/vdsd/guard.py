#!/usr/bin/env python3
"""PreToolUse workflow guard. Not an OS security boundary."""
import json, sys
from pathlib import Path
from control import ROOT, D, FILES, approved
READ = {'Read','Glob','Grep','LS','TodoWrite','TaskCreate','TaskGet','TaskList','TaskUpdate','AskUserQuestion','ToolSearch'}
WRITE = {'Write','Edit','MultiEdit','NotebookEdit'}
def decide(e):
    tool = e.get('tool_name',''); args = e.get('tool_input') or {}
    unlocked = approved()
    if tool in READ: return None
    if tool in WRITE:
        raw = args.get('file_path') or args.get('notebook_path')
        if not isinstance(raw,str) or not raw: return 'Missing target path'
        cwd = Path(e.get('cwd') or ROOT)
        lexical = cwd / raw
        target = lexical.resolve()
        if not target.is_relative_to(ROOT): return 'Writes outside project blocked'
        if any(x.is_symlink() for x in [lexical,*lexical.parents] if x != ROOT and x.is_relative_to(ROOT)):
            return 'Symlink writes blocked'
        if target.is_relative_to(ROOT/'.claude') or target == ROOT/'CLAUDE.md': return 'Control/configuration edits require owner'
        if unlocked:
            if target in [D/n for n in FILES] or (target.is_relative_to(D/'ideas') and 'captures' in target.parts):
                return 'Lock before changing approved requirements or captures'
            return None
        if target.is_relative_to(D) and target.suffix.lower()=='.md':
            if 'captures' in target.parts and target.exists(): return 'Original captures are immutable'
            return None
        return 'Locked: only Markdown planning documents may be edited'
    if unlocked: return None  # Normal Claude permissions still apply; shell can bypass file checks.
    return 'Locked: shell, delegation and other tools blocked; use targeted reads or human terminal'
if __name__ == '__main__':
    try: reason = decide(json.load(sys.stdin))
    except Exception: reason = 'VDSD guard could not validate request'
    if reason:
        print(json.dumps({'hookSpecificOutput':{'hookEventName':'PreToolUse','permissionDecision':'deny','permissionDecisionReason':reason}}))
