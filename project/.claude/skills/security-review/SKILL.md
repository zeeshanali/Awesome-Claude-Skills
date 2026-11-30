---
name: security-review
description: VDSD security review procedure
disable-model-invocation: true
---
# Security Review

Read CLAUDE.md and docs/vdsd/STATE.md and CHECKPOINT.md. Follow .claude/vdsd/PROTOCOL.md. Use only relevant evidence. Never fabricate status, tests, or approval. Never approve on behalf of the owner.

Inspect relevant trust boundaries, authorization, input validation, dependencies and secret handling. Record risks and remediation proposals without exposing secrets or performing live attacks. No code or external tests without authorization.

User context: $ARGUMENTS
