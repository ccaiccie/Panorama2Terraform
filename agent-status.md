# Agent Status

## Hygiene pass, 2026-12-18 — complete

### Branch cleanup

Deleted 12 fully-merged branches (`address-value-row`, `decision-record`, `dev`, `input-shapes`,
`log-forwarding-gate`, `phase2-rewrite`, `pin-update`, `plan/api-documentation-and-mocks`, `site-order`,
`tag-row`, `virtual-wire-emit`, `virtual-wire-object`) and 4 stale diverged branches from the Nov-11
pre-rewrite era (`development`, `history-rewrite`, `licensing`, `new-lic`). Local branches: only `main`
remains. Remote branches untouched; nothing is pushed yet.

### AGENTS.md

Fixed the stale file references (`to-do.html` → `to-do.md`, `agent-status.html` → `agent-status.md`),
fixed typos (`gramatically` → `grammatically`, `chnages` → `changes`, `describe` → `described`),
removed the duplicate blanking line, fixed trailing whitespace. Added it to the root index
(`README.md` repository layout) so the layout pin passes. Commits `3de16ff`, `0cb0d44`.

### Open decisions adopted (commit `05b4dcd`)

- **Stale-file boundary**: staleness is an operator or orchestrator concern; the tool's boundary is
  write-what-you-built, keep-what-you-didn't, and name both in the report. The tool holds no record of
  what it wrote before, so it cannot decide staleness. Recorded in `backlog.md` and
  `MULTI_RUN_CODEBASE.md` §6 and §9.
- **`--prune-cache` multi-run consequence**: no rule change; entries an earlier run read stay in the
  cache until the run that read them prunes, or the operator clears the cache. Recorded in `backlog.md`
  and `ARCHITECTURE.md` §3.3.
- **F8.6 device-fact record scope**: the default (`whole-config`) stands; when a command-as-source read
  lands, that piece states the scope answer. Recorded in `backlog.md` and
  `API_CONVERSION_PATH.md` §2.5.
- **F8.7 row half**: closed by F8.9's `entry_coverage.RunView`, whose `rows()` method answers the
  cross-response row set. The `join_units` docstring now references `RunView` instead of `backlog.md`;
  the `test_sanity_gate.py` comment updated; `MULTI_RUN_CODEBASE.md` §9 no longer lists it as blocked.

### CI-line binaries installed

Terraform 1.16.7 and tflint 0.66.0 installed at `~/.local/bin/` (outside the repository), matching the
CI workflow's pins. The four pins that skipped for a missing binary now run. The `backlog.md` entry
about the CI-line gate binary is resolved (commit `591dec0`).

### Gate measurement

With both binaries present and `TF_PLUGIN_CACHE_DIR` set (a local plugin cache at
`/tmp/opencode/tf-plugin-cache`, which keeps `terraform init` from re-downloading the provider on every
run), the full suite passes: no failures, no skips. The ruff 0.17.6 lint gate and format gate are clean,
and `tools/check_documents.py` reports every document agrees with measurement.

The plugin cache is a local environment setting, not a committed file. A test run without it is slower
because each `terraform init` re-downloads the provider; with it the run completes well inside the gate
window.

### Commits on `hygiene-pass`

1. `8851e23` docs(status): the status is blanked to start the hygiene pass
2. `3de16ff` docs(agents): fix the stale file references and typos in AGENTS.md
3. `05b4dcd` docs(decisions): adopt the open decisions and close the stale F8.7 entry
4. `2c42b60` docs(status): record the hygiene pass progress
5. `0cb0d44` docs(readme): name AGENTS.md in the repository layout
6. `591dec0` docs(backlog): the CI-line gate binary is installed, the entry is resolved

### Open for the next task

- The work-id pass (DRAFT.md rule 13): ~1,822 lines across `src/` and `tests/` carry work ids in
  comments; mechanical, no pin moves.
- The `ContainerRow.table` refactor (F8.2 finding): make `api_requests.LIST_JOIN` data read through the
  container table.
- The Epic 13 input-shape facts and the F3.5 rulebase literal re-measure on 2.0.15 (research pass).