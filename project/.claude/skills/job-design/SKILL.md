---
name: job-design
description: VDSD job design procedure
disable-model-invocation: true
---
# Job Design

Read CLAUDE.md and docs/vdsd/STATE.md and CHECKPOINT.md. Follow .claude/vdsd/PROTOCOL.md. Use only relevant evidence. Never fabricate status, tests, or approval. Never approve on behalf of the owner.

Design deterministic resumable batch jobs with checkpoints, idempotency, bounded retries, logs and validation. No AI polling; implement only under approved plan. No job runner bundled.

User context: $ARGUMENTS
