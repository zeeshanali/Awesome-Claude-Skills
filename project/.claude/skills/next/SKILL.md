---
name: next
description: Recommend the single next VDSD workflow step from saved project evidence without repeating work or modifying files.
disable-model-invocation: true
---

# Next VDSD step

Read `.claude/vdsd/WORKFLOW.md` and follow its read-only navigation protocol. Use `$ARGUMENTS` as optional user context (e.g. "I am ready to plan" or "I have more voice notes"); it is not implementation authorization. If the protocol is missing, report the missing file and stop. Do not edit files, execute shell commands, invoke other skills, launch agents or perform actual planning/implementation. Keep inspection targeted and concise.

Return:
- **Project:** greenfield / brownfield / unknown; active idea ID if known.
- **Current stage:** state supported by saved evidence.
- **Next:** one exact slash command or human terminal command, or one clarifying question if indispensable. During capture, give the capture/consolidate alternatives if readiness is unknown.
- **Why:** one short sentence with evidence file(s).
- **Do not repeat:** completed stages relevant to this decision (if any).

Never infer permission to build. If the next step depends on approval validity, ask the human to check the terminal status. Never automatically execute the next step.
