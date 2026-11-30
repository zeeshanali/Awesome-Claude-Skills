# Brownfield adoption
1. Human locks, runs inventory.py in terminal. Record owner intent, exclusions, revision and dirty state. Inventory covers tracked files; review untracked files separately.
2. Inspect modules incrementally, prioritizing entrypoints and owner priorities; exclude vendor/generated files and secrets. Cite paths/symbols and tests.
3. Recover features, requirements, decisions, architecture and gaps. Label observed/documented/inferred/confirmed/unknown/proposed. Existing tests are not proof they pass.
4. Generate baseline documents and SYSTEM_MAP.md; checkpoint each completed module in baseline/PROGRESS.md. No source edits or execution.
5. Owner validates baseline and intended requirements; record revision and limitations. Preserve current idea. No automatic build.
6. After verification refresh inventory and sync affected modules/dependencies. Compare against last validated evidence; do not assume latest inventory itself is validated.
