# Agent Status

## Current position (the address `value` row piece, merged into main at `5722f46`, 2026-12-16)

The pass ran in the `address-value-row` worktree on top of main at `f07ab29` and merged into main by
fast-forward on 2026-12-16, so main and the branch `address-value-row` name the same commits. The pass is
five commits: `0f57a7f` (the status blanked), `1c0b92f` (the plan), `31c0c02` (the row and the scan read),
`627f834` (the documents and the tracking entries) and `5722f46` (the status record). Nothing is pushed:
`origin/main` still names `ae20ba5`. The worktree is removed now that the branch is merged. The comparison
table holds the address `value` row under the four printed names, the scan compares against whichever name
the state entry holds, and the pins and the documents follow the row.

## What the piece landed

- The comparison table holds the address `value` row: `STATE_PROPERTY_NAMES` holds the four printed names in
  one frozenset for the `value` parse key — `fqdn`, `ip_netmask`, `ip_range`, `ip_wildcard`, one per declared
  type — `state_name_for` answers the row as it stands, and `drift_properties` compares the run's value
  against each name the state entry holds, sorted for determinism. One name reads exactly as before.
- The committed drift bytes do not move: the committed state fixture holds v1-shaped `panos_address` entries
  (`value` and `type` attributes and none of the four names), so `value` goes from compared-equal to
  not-compared and no drift item arises either way.
- The pins move with the row: the measured-pairs pin maps a multi-name key to a set and reads the constants
  at 3 and 5, the no-row pin is renamed to
  `tests/test_state_coverage.py::test_a_parse_key_the_run_prints_under_four_names_holds_the_four_names_as_one_row`,
  the AST pin reads the frozenset and set shapes and expands the table name for name, and one pin joins the
  drift group, `tests/test_state_coverage.py::test_the_value_row_compares_against_whichever_name_the_state_entry_holds`,
  with a state entry built in-test, because no committed byte holds an entry with one of the four names.
- `docs/ARCHITECTURE.md` §3.2 states the set row and the current measured counts, §7 names the name or names
  the table gives; the address `value` decision entry closes in `backlog.md`, and `to-do.md` holds the two
  pieces the decisions leave open.

## Gate measurement on this tree (2026-12-16, single-threaded)

Measured on the branch tree at `627f834`, before this record; the record is a document-only commit, and the
three fast checks were re-run on main after the merge and are green there. The format count reads one file
higher on main, `122` rather than `121`, because main's working tree holds the untracked `AGENTS.md` at the
root and the worktree does not; every tracked file is formatted in both trees.

| Command | Answer |
|---|---|
| `/tmp/opencode/ruff17venv/bin/ruff check .` (ruff 0.17.6, the version `requirements.txt` pins; `ruff` on `PATH` is 0.16.10) | `All checks passed!` |
| `/tmp/opencode/ruff17venv/bin/ruff format --check .` | `121 files already formatted` |
| `python3 tools/check_documents.py` | `Every document agrees with measurement.` |
| `python3 -m pytest -p no:cacheprovider` | `2062 passed, 4 skipped in 445.61s (0:07:25)`, exit 0. The 4 skips are the four `pytest.skip("tflint binary not found ...")` sites in `tests/test_sanity_gate.py`; `which tflint` prints nothing. |

## Open for the next task

- The two pieces the decisions leave open are named in `to-do.md`: the tag row — `description` leaves the
  `panos_administrative_tag` row and the emitter's fallback read leaves with it — and the site record's order,
  the `directory` join rule. Each takes its acceptance criteria in `acceptance.md` before code.
- `14B.2` stays blocked on the F3.5 rulebase value, and decision 7 of `docs/IMPORT_BINDING.md` §2 stays
  untaken.
- The unit tag value and the unit nesting still reach no printed line (`backlog.md`), and the level a live
  Panorama export writes for a virtual-wire unit is still a live-target fact (`backlog.md`).
- Manual testing a human operator still owes: `tflint` against the generated output (absent on this machine,
  so the four skips stand; the CI terraform-gate job is the re-measurement point), and `terraform
  validate`/`plan`/`apply` against a live Panorama export.