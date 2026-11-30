---
name: start-build
description: VDSD start build procedure
disable-model-invocation: true
---
# Start Build

Read CLAUDE.md and docs/vdsd/STATE.md and CHECKPOINT.md. Follow .claude/vdsd/PROTOCOL.md. Use only relevant evidence. Never fabricate status, tests, or approval. Never approve on behalf of the owner.

Require actual current terminal approval and matching idea/revision. Check control.py status via permitted tool or human report. Do not start if locked. Execute approved tasks in dependency order, verify locally, update checkpoint and traceability after each task. Do not edit hashed planning documents. Stop at blockers or scope change. Auto-continue requires separate human arm and explicit skill.

User context: $ARGUMENTS
