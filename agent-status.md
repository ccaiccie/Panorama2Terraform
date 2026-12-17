# Agent Status

## Current position (the five open decisions are recorded, merged into main at `9a163d6`, 2026-12-16)

The pass was drafted in the `decision-record` worktree on top of main at `c188204` and merged into main by
fast-forward on 2026-12-16, so main and the branch `decision-record` name the same commits. The pass is five
commits: `d91abfb` (the status blanked), `cc4fab3` (the backlog records), `3e81221` (to-do.md), `35d3921` (the
three API references) and `9a163d6` (the status record). Nothing is pushed: `origin/main` still names
`ae20ba5`. The worktree is removed now that the branch is merged. No code, fixture, golden or pin moves: the
five decisions that needed a choice rather than a measurement are taken and recorded in `backlog.md`, the
pieces three of them unlock are named in `to-do.md`, and the documents that named the error-code decision as
open name it as taken.

## The decisions, and where each one lands

- The error-code data table is declined: the response check keeps the code-0-only acceptance, because the tool
  refuses a non-success response either way and writes no cache entry, and a documented code is not a measured
  value the project can verify offline. Recorded in `backlog.md`; `docs/API_DOCUMENTATION_AND_MOCKS.md` §5,
  `docs/API_CONVERSION_PATH.md` §5 and `tools/README.md` name it as taken. No piece follows.
- The address `value` pair takes the set-of-names row: `STATE_PROPERTY_NAMES` holds the four printed names as
  one set for the `value` parse key, and the scan compares the run's `value` against whichever of the four the
  state entry holds. The choice over the scan reading the entry's declared type, because that option states a
  second name-mapping site beside the table. The piece is named in `to-do.md`.
- The tag row drops the `description` key, and the emitter's fallback read leaves with it in the same change:
  the documented tag shape carries name, color, comments and disable-override and no description field, so the
  fallback is dead code and a fixture would state a field the shape never carries. The piece is named in
  `to-do.md`.
- The merged site record takes the directory order rule: `site_data` states the order rule for a row it reads
  back — the join field, `directory`, the only identity a site row states — and `codebase_state.JOIN_KEYS`
  names it for the site record. The piece is named in `to-do.md`, and no byte changes on the committed corpus.
- The merged ownership set holds one row per entry identity: ownership is a per-entry fact, the merge rule
  replaces the codebase's row with the run's row, and one row per identity keeps the gate's read to one owner
  answer per name. This is what the merge already holds and what rule 3 of `docs/MULTI_RUN_CODEBASE.md` states
  as the ownership record's join key. No piece follows.

## Gate measurement on this tree (2026-12-16, single-threaded)

Measured on the branch tree at `9a163d6` before the merge; the merge note above is the one change main holds
above it, and the three fast checks were re-run on main after it. The format count reads one file higher on
main, `122` rather than `121`, because main's working tree holds the untracked `AGENTS.md` at the root and
the worktree does not; every tracked file is formatted in both trees.

| Command | Answer |
|---|---|
| `/tmp/opencode/ruff17venv/bin/ruff check .` (ruff 0.17.6, the version `requirements.txt` pins; `ruff` on `PATH` is 0.16.10) | `All checks passed!` |
| `/tmp/opencode/ruff17venv/bin/ruff format --check .` | `121 files already formatted` |
| `python3 tools/check_documents.py` | `Every document agrees with measurement.` |
| `python3 -m pytest -p no:cacheprovider` | `2061 passed, 4 skipped in 373.22s (0:06:13)`, exit 0. The 4 skips are the four `pytest.skip("tflint binary not found ...")` sites in `tests/test_sanity_gate.py`; `which tflint` prints nothing. |

## Open for the next task

- The three pieces the decisions unlock are named in `to-do.md`, and each takes its acceptance criteria in
  `acceptance.md` before code, following the project rule.
- `14B.2` stays blocked on the F3.5 rulebase value, and decision 7 of `docs/IMPORT_BINDING.md` §2 stays
  untaken.
- The unit tag value and the unit nesting still reach no printed line (`backlog.md`), and the level a live
  Panorama export writes for a virtual-wire unit is still a live-target fact (`backlog.md`).
- Manual testing a human operator still owes: `tflint` against the generated output (absent on this machine,
  so the four skips stand; the CI terraform-gate job is the re-measurement point), and `terraform
  validate`/`plan`/`apply` against a live Panorama export.