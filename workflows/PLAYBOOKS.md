# Manual playbooks

These are reference sequences, not executable orchestration. Use `/next` when unsure and skip stages already supported by current evidence.

| Scenario | Sequence |
|---|---|
| New application | greenfield-start → capture (repeat) → consolidate → discover → prepare-plan → review-plan → terminal approval → start-build → verify → checkpoint |
| Adopt existing application | terminal lock and inventory → adopt-project → validate-baseline → new-idea → capture → consolidate → discover → impact-analysis → prepare-plan → review-plan → approval → start-build → verify → inventory and sync-baseline → checkpoint |
| Another independent idea | finish and checkpoint prior work → terminal lock → iterate → capture → normal lifecycle |
| Change current scope | stop auto-continue → lock → reopen-capture → capture → consolidate → targeted discovery/impact → revise-plan → review-plan → fresh approval |
| Interrupted work | workflow-status → check actual approval → resume-work if current scope remains approved |
| Unattended build | approved plan → start-build → human arm → auto-continue → inspect status and test evidence |
