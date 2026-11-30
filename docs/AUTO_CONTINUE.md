# Auto-continue
The unified installer already installs the Stop, StopFailure and SessionEnd hooks. It never arms continuation. Read normal permissions and validate hooks in a disposable project first.

After human approval and `/start-build`, arm from a human terminal while no other Claude turn is running:

```bash
python3 .claude/vdsd/auto_continue.py arm --minutes 90 --max-continuations 8
```

Type AUTO; invoke `/auto-continue`. The first valid marker binds to that session; use only one session for this project. Stop hook requests another turn when checkpoint hash changes and current approval matches the armed approval. DONE/BLOCKED markers, time limits, unchanged checkpoint, invalid approval or maximum count stop it. Missing expected event fields fail closed for continuation. No AI evaluator or polling loop. Each model turn still consumes quota. No guarantee that an assistant honestly records progress; inspect test evidence.

Status: `python3 .claude/vdsd/auto_continue.py status`. Disarm: `python3 .claude/vdsd/auto_continue.py stop`. Interrupt running turn separately. Before changing scope, stop and lock. The limits do not kill running turns or guarantee a token ceiling. Permission prompts, IDE disconnection, rate limits and incompatible hook events can interrupt work. Never enable permission bypass. Do not combine with native goals, loops or another Stop hook that extends the run. No deployment or push authorization is granted. The hook uses local fcntl file locking (Linux/macOS). Test with your actual Claude Code version.
