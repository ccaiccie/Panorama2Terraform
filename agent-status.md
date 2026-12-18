# Agent Status

## Current position (the site order piece, merged into main at `7045d78`, 2026-12-18)

The pass ran in the `site-order` worktree on top of main at `bce127c` and merged into main by fast-forward on
2026-12-18, so main and the branch `site-order` name the same commits. The pass is five commits: `e868452` (the
status blanked), `1639ae0` (the plan), `b71e6c9` (the rule and the read-back), `2b3865a` (the documents and
the tracking entries) and `7045d78` (the status record). Nothing is pushed: `origin/main` still names
`ae20ba5`. The worktree is removed now that the branch is merged. The site record states the directory order
rule as data, `build_rows` writes the rows and `parse_rows` reads them back in it, the join table names the
rule for the site record, and the pins and the documents follow the rule.

## What the piece landed

- The site record states its order rule as data: `site_data.SITE_ROW_ORDER_FIELDS` is the join field,
  `directory`, the only identity a site row states, because a site row names no scope facts. The constant's
  comment names the join table that reads it, and rule 3 of the module docstring states the rule for a row
  the record reads back.
- `build_rows` writes the rows in the rule, and `parse_rows` reads a written file back in the same order —
  "in identity order" — the way the three other record modules read back in their own order rule
  (`unit_manifest.FACT_KEYS`, `ownership.row_key`, `reference_edges.FIELD_ORDER`). The site record was the
  one record of the four that did not sort on read-back.
- The merge reads the site set through the record's own rule: the site row of `codebase_state.JOIN_KEYS`
  names `site_data.SITE_ROW_ORDER_FIELDS` in place of nothing, and rule 4 names the site rule with the three
  it already names. The fallback branch of `merge_rows` stays as the table's contract: a record that states
  no order rule is read in the order the join key states it.
- No committed byte moves: the file order is already the join-key order on every fixture the read rule
  accepts (measured 2026-12-17 on all six fixtures that name a site value), so the run writes the same
  `SITE_DATA.json` and the same `site.auto.tfvars`, the goldens hold, and the data rule reports the same
  findings on the same rows. The merge output does not move either: the fallback sorted the merged site set
  by the join key, and the record's own rule is the same field.
- The pins move with the rule:
  `tests/test_site_data.py::test_the_fields_print_in_the_declared_order` reads the order the rule states and
  pins the constant, and
  `tests/test_codebase_state.py::test_the_join_key_for_the_site_record_is_the_unit_identity_read_as_directory`
  reads that the record's order rule is the one the record states, the read the ownership pin already holds
  for its key rule.
  `tests/test_codebase_state.py::test_the_order_of_a_merged_set_is_the_order_each_record_states_not_the_order_of_writes`
  reads the table generically, so its code does not move and its docstring names the site rule.
- The tracking entries follow the landing: `backlog.md` closes the site decision entry, the piece fills it;
  `to-do.md` drops the section whole, because the three pieces the decisions of 2026-12-16 unlock have all
  landed and the file holds open work only; §3 rule 4 of `docs/MULTI_RUN_CODEBASE.md` names the site order
  rule in place of the backlog condition, and the §1 row of `docs/ARCHITECTURE.md` states that the rows read
  back in the order `SITE_ROW_ORDER_FIELDS` states.

The decision series of 2026-12-16 is whole now: the address `value` and tag pieces landed 2026-12-16, and
this piece is the third of the three. The error-code and ownership decisions name no piece.

## Gate measurement on this tree (2026-12-18, single-threaded)

Measured on the branch tree at `2b3865a` on 2026-12-17, and this record is written 2026-12-18: the commits
between the measurement and this record change no byte, the record is a document-only commit, and the three
fast checks were re-run on main after the merge and are green there. The format count reads one file higher
on main, `122` rather than `121`, because main's working tree holds the untracked `AGENTS.md` at the root
and the worktree does not; every tracked file is formatted in both trees.

| Command | Answer |
|---|---|
| `/tmp/opencode/ruff17venv/bin/ruff check .` (ruff 0.17.6, the version `requirements.txt` pins; `ruff` on `PATH` is 0.16.10) | `All checks passed!` |
| `/tmp/opencode/ruff17venv/bin/ruff format --check .` | `121 files already formatted` |
| `python3 tools/check_documents.py` | `Every document agrees with measurement.` |
| `python3 -m pytest -p no:cacheprovider` | `2062 passed, 4 skipped in 441.39s (0:07:21)`, exit 0. The 4 skips are the four `pytest.skip("tflint binary not found ...")` sites in `tests/test_sanity_gate.py`; `which tflint` prints nothing. |

## Open for the next task

- The pieces the decisions of 2026-12-16 leave open are gone: all three landed, and `to-do.md` holds no
  section for them.
- `14B.2` stays blocked on the F3.5 rulebase value and on a source that states the position a live rulebase
  holds, and decision 7 of `docs/IMPORT_BINDING.md` §2 stays untaken.
- The unit tag value and the unit nesting still reach no printed line (`backlog.md`), and the level a live
  Panorama export writes for a virtual-wire unit is still a live-target fact (`backlog.md`).
- The remaining open work is feature-sized and blocked on a fact the tool cannot read offline, recorded in
  `backlog.md` and `to-do.md`: the rulebase value string and the rule position from a live target (F3.5), a
  provider location shape for a config entry inside a stack, the EDL `certificate_profile` field, the
  per-entry report `profile_name` column, and the two path-2 live facts in `docs/API_CONVERSION_PATH.md` §4.
- Manual testing a human operator still owes: `tflint` against the generated output (absent on this machine,
  so the four skips stand; the CI terraform-gate job is the re-measurement point), and `terraform
  validate`/`plan`/`apply` against a live Panorama export.