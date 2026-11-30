# Validation report

The local suite passed 10 tests on the release build. It covers fresh/repeated installation, preservation of existing docs and permissions, conflict refusal, planning guard decisions, hash invalidation, refusal of noninteractive approval, raw capture, incremental inventory, continuation/session limits, unchanged-checkpoint stopping, manual stop, completion marker and metadata-only logging.

Run `python3 -m unittest discover -s tests -v` to reproduce. Approval snapshots and arm state in hook tests are fixtures; tests do not exercise real human terminal interaction or Claude inference. No live CLI/VS Code integration, large-codebase adoption, measured usage savings, native Windows or external dispatcher testing was performed. The GitHub Actions workflow is provided but has not yet run on GitHub.

## 3.3.1 source reconciliation validation
The original 10-test suite passed again. Separate disposable-project migration checks used the actual uploaded 3.2 installer, actual workflow and auto-continue add-on installers, then 3.3.1 preflight, upgrade and repeated upgrade. Confirmed preservation of owner requirements, original capture, and custom CLAUDE.md guidance; 57 skills, 22 agent definitions, locked approval, disarmed continuation, no duplicate hook commands within each event. A customized 3.2 capture skill was refused. These migration checks were run locally and are not yet part of CI. No live Claude Code or systemd integration validation.
