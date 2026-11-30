---
name: refactor
description: VDSD refactor procedure
disable-model-invocation: true
---
# Refactor

Read CLAUDE.md and docs/vdsd/STATE.md and CHECKPOINT.md. Follow .claude/vdsd/PROTOCOL.md. Use only relevant evidence. Never fabricate status, tests, or approval. Never approve on behalf of the owner.

Identify maintainability issue, invariants, affected modules and regression checks. Propose focused change and rollback; no broad rewrite or code before approval.

User context: $ARGUMENTS
