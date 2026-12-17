# Agent Status

## Current position (the tag row piece, merged into main at `47afd38`, 2026-12-16)

The pass ran in the `tag-row` worktree on top of main at `6429b6b` and merged into main by fast-forward on
2026-12-16, so main and the branch `tag-row` name the same commits. The pass is five commits: `80d02a9` (the
status blanked), `9d49dcc` (the plan), `ed8a241` (the row and the emitter read), `93ac18d` (the documents and
the tracking entries) and `47afd38` (the status record). Nothing is pushed: `origin/main` still names
`ae20ba5`. The worktree is removed now that the branch is merged. The `panos_administrative_tag` row declares
the shape the documented tag carries, the emitter reads the tag text through `comments` alone, and the pins
and the documents follow the row.

## What the piece landed

- The matrix row and the emitter read: the `panos_administrative_tag` row drops the `description` key and
  declares `("color", "comments", "disable_override")`, the shape the documented tag carries and `parse_tags`
  fills, and the emitter's fallback read leaves with it in the same change, which the matrix's maintenance duty
  requires: `generate_tags` reads the tag text through `comments` alone, and the method docstring and the read
  comment state the parse fills the field.
- No committed byte moves: no fixture entry states a `description` on a tag, so the emitter prints the same
  blocks and the goldens are unchanged, and no fixture follows, because a fixture would state a field the
  documented shape never carries.
- The drift scan does not move: the scan compares only a property the row declares and the run captured, and
  the run never captured `description`, so the key was never compared. No state fixture holds a tag entry, so
  no drift expectation moves.
- The measurement counts hold: the tag row reaches a pair through `comments` and `disable_override` before and
  after, so the 49 rows, 35 types reach a pair, 16 rows reach no field, three types hold a row and five table
  rows all stand, and `STATE_PROPERTY_NAMES` gains no row. The table comment drops the tag-text sentence, and
  §3.2 of `docs/ARCHITECTURE.md` drops the sentence that named it.
- The pins move with the row:
  `tests/test_property_coverage.py::test_the_scan_cannot_see_a_field_the_parse_stored_empty` reads the three
  properties and its docstring names the three the emitter reads, and
  `tests/test_property_coverage.py::test_the_pair_answer_inherits_the_blind_side_the_scan_states` reads the
  three-key read record. The pins that read the matrix as data hold the new shape without a move.
- `backlog.md` closes the tag decision entry, the piece fills it, and `to-do.md` holds the one piece the
  decisions leave open.

## Gate measurement on this tree (2026-12-16, single-threaded)

Measured on the branch tree at `93ac18d`, before this record; the record is a document-only commit, and the
three fast checks were re-run on main after the merge and are green there. The format count reads one file
higher on main, `122` rather than `121`, because main's working tree holds the untracked `AGENTS.md` at the
root and the worktree does not; every tracked file is formatted in both trees.

| Command | Answer |
|---|---|
| `/tmp/opencode/ruff17venv/bin/ruff check .` (ruff 0.17.6, the version `requirements.txt` pins; `ruff` on `PATH` is 0.16.10) | `All checks passed!` |
| `/tmp/opencode/ruff17venv/bin/ruff format --check .` | `121 files already formatted` |
| `python3 tools/check_documents.py` | `Every document agrees with measurement.` |
| `python3 -m pytest -p no:cacheprovider` | `2062 passed, 4 skipped in 394.10s (0:06:34)`, exit 0. The 4 skips are the four `pytest.skip("tflint binary not found ...")` sites in `tests/test_sanity_gate.py`; `which tflint` prints nothing. |

## Open for the next task

- The one piece the decisions leave open is named in `to-do.md`: the site record's order — `site_data` states
  the order rule for a row it reads back, the join field, `directory`, and `codebase_state.JOIN_KEYS` names it
  for the site record. It takes its acceptance criteria in `acceptance.md` before code.
- `14B.2` stays blocked on the F3.5 rulebase value, and decision 7 of `docs/IMPORT_BINDING.md` §2 stays
  untaken.
- The unit tag value and the unit nesting still reach no printed line (`backlog.md`), and the level a live
  Panorama export writes for a virtual-wire unit is still a live-target fact (`backlog.md`).
- Manual testing a human operator still owes: `tflint` against the generated output (absent on this machine,
  so the four skips stand; the CI terraform-gate job is the re-measurement point), and `terraform
  validate`/`plan`/`apply` against a live Panorama export.