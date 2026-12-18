# Agent Status

## Hygiene pass, 2026-12-18

### Done

1. **Branch cleanup**: deleted 12 fully-merged branches and 4 stale diverged branches (Nov-11 pre-rewrite relics). Local branches: only `main` remains.
2. **AGENTS.md**: fixed the stale `.html` references (`to-do.html` → `to-do.md`, `agent-status.html` → `agent-status.md`), fixed typos (`gramatically` → `grammatically`, `chnages` → `changes`, `describe` → `described`), removed the duplicate blanking line, fixed trailing whitespace. Committed as `3de16ff`.
3. **Open decisions adopted** (commit `05b4dcd`):
   - **Stale-file boundary**: staleness is an operator/orchestrator concern; the tool's boundary is write-what-you-built, keep-what-you-didn't, name both in the report. Recorded in `backlog.md` and `MULTI_RUN_CODEBASE.md` §6/§9.
   - **`--prune-cache` multi-run consequence**: no rule change; entries an earlier run read stay in the cache until the run that read them prunes, or the operator clears the cache. Recorded in `backlog.md` and `ARCHITECTURE.md` §3.3.
   - **F8.6 device-fact record scope**: the default stands (`whole-config`); when a command-as-source read lands, that piece states the scope answer. Recorded in `backlog.md` and `API_CONVERSION_PATH.md` §2.5.
   - **F8.7 row half**: closed by F8.9's `RunView`, which answers `rows()` across responses. The `join_units` docstring now references `entry_coverage.RunView` instead of `backlog.md`. The `test_sanity_gate.py` comment updated. `MULTI_RUN_CODEBASE.md` §9 no longer lists it as blocked.

### In progress

- Test run (`test_api_requests.py`, `test_sanity_gate.py`) in background to verify the docstring/comment changes don't break anything.

### Next

- Install `tflint` and Terraform 1.16.7 to close the four test skips and the CI-line gate measurement.
- Update `agent-status.md` with the final state after tests pass.