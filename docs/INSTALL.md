# Install and migrate

## Fresh install (new or existing application)
1. Read `install.py`, project scripts and skills. Back up/commit the application, close active Claude sessions. Use a non-root account.
2. Ensure Python 3.10+, Git if adopting existing code, and Claude Code installed on the machine that owns the workspace. No pip dependencies.
3. Run `python3 /path/to/VDSD/install.py /path/to/app --check`, then the same without `--check`. Use an existing directory.
4. Inspect `.claude/settings.json`, `CLAUDE.md` and `.gitignore`. Existing hook entries and permissions are preserved; missing files copied. Changed configuration files backed up under `.vdsd-backups/`. Installation is not transactional on disk failure; restore backups if needed.
5. Run `python3 .claude/vdsd/control.py status` from project root; expect LOCKED. Start fresh Claude session, inspect `/hooks`, and verify `/next` is available. Try a harmless locked source edit in a disposable test repo and confirm it is denied. Verify approval invalidation and auto-continue with a tiny test project before real use.

## Upgrade a known 3.2 or 3.3.0 installation
Stop all Claude sessions and auto-continuation, lock in the terminal, and back up the entire project including untracked captures. Test on a disposable copy first.

```bash
python3 /path/to/VDSD/install.py /path/to/app --upgrade-known --check
python3 /path/to/VDSD/install.py /path/to/app --upgrade-known
```

Only files matching exact original release or supplied add-on SHA-256 hashes are replaced, with backups. Existing project documents are not overwritten. Exact legacy instruction blocks are replaced; custom conflicting files or blocks cause refusal before writes. Unknown versions require manual reconciliation. Existing hook entries and permissions remain; inspect hooks for duplicate custom commands. Old approval and continuation state are invalidated. Run `/review-plan` to produce `Status: READY` before approving any existing plan again. Check `control.py status` is LOCKED, restart Claude and validate with a small iteration.

## Optional Linux systemd user monitor
```bash
mkdir -p ~/.local/share/vdsd ~/.config/systemd/user
cp /path/to/VDSD/sentinel/status.py ~/.local/share/vdsd/
cp /path/to/VDSD/sentinel/vdsd-monitor.{service,timer} ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now vdsd-monitor.timer
journalctl --user -u vdsd-monitor.service -n 30
```
The default timer reads local event metadata only. Optional manual connectivity checks use `status.py --check-network`; no inference or quota checking. Systemd requires a running user manager and has not been live-tested here.

## Removing VDSD
Stop/lock first; close sessions. Restore the saved configuration or remove only VDSD hook entries and the managed instruction block, keeping unrelated changes. Archive your docs and remove only VDSD-owned skill/agent/script files after comparison. Do not delete project source or historical captures. No automated uninstall is provided.

## Troubleshooting
- Hidden files: `ls -la .claude`, `find .claude/skills -name SKILL.md`.
- Skills missing: check workspace root and restart session.
- Planning shell blocked: intended; run deterministic utilities yourself in terminal. Do not unlock just for discovery.
- Approval fails: read review and ensure exact `Status: READY`; review all hashed files, then approve interactively.
- Auto-continue fails: inspect hooks, approval, state, checkpoint, marker and installed Claude version. Never bypass permissions to resolve this.
