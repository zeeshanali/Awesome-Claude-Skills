---
name: auto-continue
description: Continue one approved VDSD implementation iteration without routine handoffs; checkpoint and stop safely.
disable-model-invocation: true
---
# Unattended implementation

Use only after the human approves the current VDSD plan and explicitly invokes this skill. Read CLAUDE.md, docs/vdsd/STATE.md, SCOPE.md, PLAN.md, REVIEW.md and CHECKPOINT.md. Read .claude/vdsd/auto-continue-state.json if present. Confirm approval with the existing control status (if unavailable, stop); never approve, arm or rearm on the human's behalf. If an active arm is missing or expired, tell the owner to arm from their terminal. Do not modify control scripts, approval files, hook settings or the auto-continue state.

Work through the approved plan in dependency order, one bounded task at a time. Resume from actual checkpoint evidence, not guesses. Use the current model if adequate; do not launch extra agents or expensive escalation without approval. Do not stop just to ask permission for the next ordinary approved task. Use only normally permitted tools. Never approve your own permission prompts, bypass controls, deploy, push, delete data, change secrets, modify production, install unapproved dependencies or expand scope. Keep edits local to the approved iteration. Do not change hashed plan documents during build.

After each completed task or meaningful milestone, update docs/vdsd/CHECKPOINT.md with iteration and task IDs, completed and remaining tasks, changed files, actual test commands/results, blockers and next task. Never mark unverified work complete. For a small recoverable error, make at most two focused repair attempts per task; stop if repeated failure or ambiguity remains. If background jobs are running, let their native completion event wake the session; do not poll using AI. Use traditional scripts for deterministic monitoring.

When approaching a natural turn boundary, if measurable progress was made, approval is still valid, no blockers remain and approved work is pending, end the final response with this exact standalone line:

VDSD_AUTO_CONTINUE

The installed command Stop hook may start another turn if armed, within its time and continuation limits. Do not emit the marker after merely restating status or without checkpoint progress. If the approved work is complete and acceptance checks are recorded, end with VDSD_AUTO_DONE on a line by itself. If there is a blocker, uncertainty, permission request, scope change, repeated failure, expired authorization or need for owner decision, checkpoint and end with VDSD_AUTO_BLOCKED on a line by itself. Report the actual reason. Do not emit more than one marker. Never treat a hook continuation as new scope or approval.
