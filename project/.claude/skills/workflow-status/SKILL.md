---
name: workflow-status
description: Show VDSD onboarding and active idea progress, blockers, stale stages and the next recommended command using saved evidence.
disable-model-invocation: true
---

# VDSD workflow status

Read `.claude/vdsd/WORKFLOW.md` and follow its read-only navigation protocol. Use `$ARGUMENTS` as optional user context, not implementation authorization. If the protocol is missing, report the missing file and stop. Do not edit files, run shell, invoke other skills, launch agents or analyze the whole repository. Use only saved evidence and targeted inspection.

Return a compact report:
1. Project type, onboarding/baseline status, active idea ID, capture count if available, current plan revision if recorded, last checkpoint and approval status (unknown unless current status is established).
2. A table of applicable stages: onboarding, capture, consolidate, discover, impact analysis, plan, review, approval, build, verify, baseline sync, checkpoint. For each use the protocol's status labels, evidence path or reason, and action if needed. Do not label an old iteration's artifact as current.
3. Blockers, stale documents, inconsistencies or missing evidence (only if relevant).
4. **Next:** one exact slash command or human terminal command, selected by the shared decision order. If capture readiness is unknown give the two alternatives; if essential context is missing ask one focused question.
5. **Already done — do not repeat:** relevant completed stages.

Use no AI subagents or additional research. Do not equate a missing evidence file with a definitive failure; label unknown. This is a read-only report, not a workflow transition or approval.
