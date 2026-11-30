# VDSD — Voice-Driven Spec Development

**Think freely. Specify deliberately. Build incrementally. Verify with evidence.**

VDSD is an independent, voice-friendly, specification-driven Agile engineering workflow for Claude Code. It helps individuals and teams turn evolving ideas into approved, testable software changes without having to rebuild their applications or repeatedly explain their entire codebase to an AI assistant.

**Version 3.3.1 · Public preview · Linux/macOS · Python 3.10+ · Claude Code**

> VDSD is not affiliated with Anthropic or OpenAI. It is a collection of AI instructions and local utilities, not a new AI model or a fully autonomous engineering platform. Review scripts and hooks before installing them.

## The problem

AI coding assistants make implementation fast, but fast implementation of an immature idea can produce expensive rework. A conversation may contain several conflicting versions of a requirement. Sessions may end because of context limits, connection interruptions or usage limits. New sessions can lose the reasoning behind earlier decisions. An existing project may have hundreds of modules but no reliable specification. Routine operations such as saving a note, indexing files or checking progress need not consume inference at all.

VDSD addresses these problems by separating idea formation from engineering, authorization and execution. It uses files as durable project knowledge and reserves AI for work that actually requires interpretation or judgment.

| Challenge | VDSD approach |
|---|---|
| Ideas mature over hours or days | Multiple capture sessions for one major idea; original notes preserved |
| Premature coding and repeated refactoring | Explicit consolidation, planning, review and human approval |
| Existing software lacks documentation | Brownfield onboarding and evidence-backed baseline reconstruction |
| Large projects exhaust context | Targeted reads, persistent module maps and tracked-file hashes |
| Session interruptions | Checkpoints and read-only workflow navigation |
| Hard to tell what is actually done | Requirements-to-task-to-test traceability; separate implemented and verified states |
| Owner away from the computer | Opt-in, bounded auto-continuation at turn boundaries |
| Wasteful inference on mechanical tasks | Local Python scripts for approval, inventory, capture and monitoring |
| One model does not suit every task | AI-driven model/effort recommendation based on actual complexity, not a fixed stage mapping |

VDSD is inspired by iterative Agile development, requirements engineering, specification-driven development, architectural decision records and human-in-the-loop automation. Voice is optional: typed notes work just as well. This is a practical workflow, not a claim that a novel methodology has been scientifically validated.

## How it works

```text
 GREENFIELD                     BROWNFIELD
 New application                Existing application
       |                               |
 /greenfield-start              /adopt-project
       |                        /validate-baseline
       |                               |
       +---------------+---------------+
                       |
                  /new-idea
                       |
                    /capture  <--- Repeat as needed
                       |
                  /consolidate
                       |
                   /discover
                       |
                /impact-analysis
                       |
                 /prepare-plan
                       |
                  /review-plan
                       |
                 HUMAN APPROVAL
                       |
                  /start-build
                       |
                /auto-continue (optional)
                       |
                    /verify
                       |
                 /sync-baseline
                       |
                  /checkpoint
                       |
                    /iterate
                       |
                 Next major idea
```

The initial baseline describes the application as it exists. The active iteration describes what should change next. The two must not be confused. Capture is not authorization to implement; a plan is not authorization either. Only the owner approves a specific snapshot of the plan.

### What is in the box?

- **57 manually invoked skills**, including greenfield, brownfield, discovery, planning, verification, navigation and auto-continue.
- **22 opt-in read-only advisory agent definitions (including all 11 original agent names for compatibility)** for specialized reviews.
- **Python utilities** for file hashing, approval validation, raw capture, tracked-file inventory, event logging and continuation control.
- **Project-local Markdown records** for captures, requirements, plans, baseline and checkpoints.
- **ChatGPT instructions** for optional voice capture and product discovery. No automatic synchronization or ChatGPT account required.
- **Sentinel** local event summary, with no AI polling.
- A single installer, tests, CI configuration, contribution and security guidance.

## Quick start

Prerequisites: Linux or macOS, Python 3.10+, Git (for brownfield inventory), and a working local or remote Claude Code session. For Remote SSH, install into the application directory on the remote host, not your laptop. Windows users may try WSL; native Windows is not supported by this release.

Clone this repository (use its actual GitHub URL), or extract the release archive. The commands below assume it is available at `$HOME/VDSD`.

```bash
VDSD="$HOME/VDSD"
PROJECT="$HOME/my-app"
mkdir -p "$PROJECT"
python3 "$VDSD/install.py" "$PROJECT" --check
python3 "$VDSD/install.py" "$PROJECT"
cd "$PROJECT"
python3 .claude/vdsd/control.py status
```

Expected: `LOCKED`. Open the application folder in Claude Code or VS Code. Start a fresh session, inspect `/hooks`, and check the [installation guide](docs/INSTALL.md). The installer does not change normal Claude permission settings, install dependencies, or create application code. It refuses conflicting customized skills. Back up/commit first and stop active Claude sessions.

### A. Greenfield: start a new application

Inside the new project, initialize Git (`git init`) and invoke the following in Claude Code, one at a time:

```text
/greenfield-start
/capture <your initial idea>
/capture <additional thoughts>
/consolidate
/discover
/prepare-plan
/review-plan
```

Read the four active planning documents (`SCOPE.md`, `PLAN.md`, `REQUIREMENTS.md`, `REVIEW.md`). Only when satisfied, run in your **own terminal**:

```bash
python3 .claude/vdsd/control.py approve
```

Type `APPROVE` when asked. The review must contain `Status: READY` on a standalone line. Back in Claude Code:

```text
/start-build
/verify
/checkpoint
```

Use `/next` whenever unsure. See [Greenfield guide](docs/GREENFIELD.md).

### B. Brownfield: adopt existing or partially finished software

Do not regenerate your application. Install VDSD into the existing repository, then run in the project terminal:

```bash
python3 .claude/vdsd/control.py lock
python3 .claude/vdsd/inventory.py
```

Inside Claude Code:

```text
/adopt-project
/validate-baseline
/new-idea
/capture <next improvement>
/consolidate
/discover
/impact-analysis
/prepare-plan
/review-plan
```

Approve from the terminal as above, then `/start-build`, `/verify`, refresh inventory from your terminal, `/sync-baseline` and `/checkpoint`. Adoption should preserve current implementation and captures. Recovered intent is not automatically a confirmed requirement. The inventory only covers tracked files. See [Brownfield guide](docs/BROWNFIELD.md).

## Everyday development

After completing and checkpointing an iteration, lock from your terminal (`python3 .claude/vdsd/control.py lock`) and use `/iterate` for another independent idea in the same application. No need to repeat onboarding. Capture additional notes with `/capture`; use `/backlog` for unrelated ideas while another iteration is underway. For changes to a plan, stop auto-continue, lock, `/reopen-capture`, reconsolidate, revise and approve again.

| Command | Purpose |
|---|---|
| `/next` | Recommend the next step from saved evidence |
| `/workflow-status` | Overall workflow and blockers |
| `/requirements-status` | Requirement-by-requirement progress and verification |
| `/capture-status` | Active idea and note count |
| `/adoption-status` | Resume or inspect brownfield adoption |
| `/resume-work` | Resume interrupted implementation with valid approval |
| `/auto-route` | Reason about model and effort for actual task complexity |
| `/auto-continue` | Continue already approved work within a human-armed budget |

See [all skills](docs/SKILLS.md), [workflow guide](docs/WORKFLOW.md) and [manual playbooks](workflows/PLAYBOOKS.md). You do not need to run every skill every iteration.

## Unattended implementation (opt-in)

After reviewing and approving the plan, invoke `/start-build`. When it returns or before beginning the next approved build turn, arm the controller from your terminal:

```bash
python3 .claude/vdsd/auto_continue.py arm --minutes 90 --max-continuations 8
```

Type `AUTO`, then invoke `/auto-continue` in the intended Claude session. The Stop hook can request another turn only when the model emits a continuation marker, the checkpoint changed, approval remains valid and limits permit. Use one session per project. Do not combine with other automatic loop mechanisms. Stop on blockers and scope changes; normal permission prompts still apply.

```bash
python3 .claude/vdsd/auto_continue.py status
python3 .claude/vdsd/auto_continue.py stop
```

Stopping prevents future continuation; interrupt the running Claude turn separately. Limits apply at turn boundaries, not as hard runtime/token caps. Actual coding still uses Claude quota. A changed checkpoint is not independent proof of success. See [unattended guide](docs/AUTO_CONTINUE.md).

## Monitor without inference

```bash
cat docs/vdsd/STATE.md docs/vdsd/CHECKPOINT.md
cat docs/vdsd/TRACEABILITY.md
python3 .claude/vdsd/control.py status
python3 .claude/vdsd/auto_continue.py status
python3 "$VDSD/sentinel/status.py"
```

Optional connectivity check: `python3 "$VDSD/sentinel/status.py" --check-network`. Linux user-systemd scheduling is documented in the installation guide. Local scripts consume no model tokens; `/workflow-status` and other AI skills do. Event logs are local metadata only; they are not a live IDE view or exact usage/quota monitor. Do not publish logs, private transcripts, secrets or project-specific requirements unintentionally.

## Repository layout

```text
VDSD/
├── README.md
├── install.py
├── project/
│   ├── .claude/
│   │   ├── skills/<name>/SKILL.md
│   │   ├── agents/
│   │   └── vdsd/          # policies and executable Python utilities
│   ├── CLAUDE.append.md
│   └── docs/vdsd/        # starter documents (not completed evidence)
├── ChatGPT/              # optional voice and discovery instructions
├── sentinel/
├── docs/
└── tests/
```

The hidden `.claude` folder is intentional; use `ls -la` or `find project -name SKILL.md` to inspect it. Skills are Markdown instructions, not executable programs. Hooks and Python utilities provide actual deterministic behavior.

## Guarantees, non-guarantees and safety

- **Implemented:** local scripts, file-hash approval binding, tracked-file inventory, workflow/requirements reporting instructions, bounded opt-in continuation hook.
- **AI-guided, not deterministic:** requirement extraction, plan quality, baseline analysis, stage recommendation, task progress and routing recommendations.
- **Not implemented:** autonomous main-session model switching, local LLM/MCP dispatcher, complete durable job runner, central dashboard, exact quota tracking or automatic restart after a disconnected IDE/usage limit.
- **Not a security sandbox:** hooks and instructions can be bypassed, especially via shell access after approval. Use normal tool permissions, least privilege, isolation, backups and human review. Do not use permission bypass modes. No automatic push, release or production deployment.
- **Not a promise of lower costs:** less repeated context and deterministic work are design goals. Measure real outcomes; no benchmarked token savings are claimed.
- Public preview: local unit/integration-style tests simulate hook inputs; live Claude Code CLI/VS Code sessions have not been validated. Verify hook compatibility on your installed version before trusting unattended work.

## Development and contribution

Run tests without an AI account or dependencies:

```bash
python3 -m unittest discover -s tests -v
```

See [local validation report](docs/TESTING.md), [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and [CHANGELOG.md](CHANGELOG.md). This release was checked against the recovered original VDSD 3.2 archive. All original skill and agent names are retained; newer skill instructions and hardened utilities are used. Exact known older files can be upgraded with `--upgrade-known`; customized files are protected. See [source reconciliation](docs/RECONCILIATION.md) and [migration guidance](docs/INSTALL.md).

## References

- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Claude Code hooks](https://code.claude.com/docs/en/hooks)
- [Claude Code settings](https://code.claude.com/docs/en/settings)
- [Manifesto for Agile Software Development](https://agilemanifesto.org/)

## License

MIT (proposed for this public release; repository owner should confirm before publication). See [LICENSE](LICENSE).
