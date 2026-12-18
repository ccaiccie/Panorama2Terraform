# Acceptance — the site record's order rule, and the merge read through it

The third of the three pieces the decisions of 2026-12-16 unlock (`to-do.md`), and the last of them:
the merged site record takes the directory order rule.

The site record is the one record of the four that states no order rule for a row it reads back:
`site_data.parse_rows` reads a written file back in the order the file states the rows, and
`codebase_state.merge_rows` reads the merged site set in the order the join key states it, because a
site row names no scope facts and so cannot state the manifest's fact order on its own. The decision of
2026-12-16 states the order rule in the record that owns the row — the join field, `directory`, which
is the only identity a site row states — and `codebase_state.JOIN_KEYS` names it for the site record,
so the merge reads the merged set through the record's own rule instead of the join-key fallback. The
choice over reading the order of the manifest row the site row joins to is rejected: the order rule runs
through each record's own rule, and a site row cannot state the manifest's fact order.

## The decision this plan reads

The decision is recorded in `backlog.md` and the piece is named in `to-do.md`; the entry leaves
`backlog.md` with the landing, because the decision is then held by the constant, the join table and
the two module docstrings. The measured agreement — the file order is already the join-key order on
every fixture the read rule accepts (2026-11-22, re-measured 2026-12-17 on every fixture that names a
site value) — is the reason no byte changes when the piece lands: the run writes the rows in the order
the rule states, and the corpus files already show that order.

## What changes

### `src/site_data.py`

- The module states the order rule as data: `SITE_ROW_ORDER_FIELDS = ("directory",)`, the join field,
  which is the only identity a site row states, because a site row names no scope facts. Rule 3 of the
  module docstring states the rule for a row the record reads back, and the constant's comment names
  the join table that reads it.
- `build_rows` writes the rows in the order the rule states, and `parse_rows` reads a written file
  back in the same order, the way the three other record modules read back in their own order rule.
- The row shape, `render`, `render_tfvars` and the refusals do not move.

### `src/codebase_state.py`

- The site record's row in `JOIN_KEYS` names `site_data.SITE_ROW_ORDER_FIELDS` as its order rule, in
  place of nothing. The join fields, the fact and the key rule do not move.
- Rule 4 names the site record's order rule with the three it already names. `merge_rows` does not
  move: the order rule it reads is the record's own for all four records, and the sentence that states
  what a record that names nothing means stays as the table's contract.

### `tests/test_site_data.py`

- `test_the_fields_print_in_the_declared_order`: the rows print out of directory order, the read-back
  assertion reads the order the rule states, and the docstring's fact is the record's own order rule
  rather than the order the run wrote. The pin reads the constant's value.

### `tests/test_codebase_state.py`

- `test_the_join_key_for_the_site_record_is_the_unit_identity_read_as_directory`: the pin reads that
  the record's order rule is the one the record states, the read the ownership pin already holds for
  its key rule.
- `test_the_order_of_a_merged_set_is_the_order_each_record_states_not_the_order_of_writes`: the
  docstring names the site record's order rule; the code does not move, because the pin reads the
  table generically.

### The documents

- `docs/MULTI_RUN_CODEBASE.md` §3 rule 4: the condition that `site_data.py` states no order rule
  leaves, and the site record's order rule is named with the pin that already holds it.
- `backlog.md`: the site decision entry closes, the piece fills it.
- `to-do.md`: the piece bullet leaves, and the section states the three pieces landed.

## What does not change

- The committed bytes. The file order is already the join-key order on every fixture the read rule
  accepts, so the run writes the same `SITE_DATA.json` bytes and the same `site.auto.tfvars` bytes,
  the goldens are unchanged, and the data rule reports the same findings on the same rows.
- The merge output: the fallback sorted the merged site set by the join key, and the record's own
  rule is the same join field, so the merged set is the same rows in the same order before and after.
- The other three records: the manifest, ownership and edge rows and their order rules do not move.
- No new pin and no renamed pin: the suite keeps 2062 passed, 4 skipped.

## Acceptance criteria

1. `site_data` states the order rule for a row it reads back — `SITE_ROW_ORDER_FIELDS`, the join
   field `directory` — `build_rows` writes the rows in it, `parse_rows` reads them back in it, and
   `codebase_state.JOIN_KEYS` names it for the site record, so `merge_rows` reads the merged site set
   through the record's own rule.
2. The two pins that read the order hold the new shape: the declared-order pin reads the order the
   rule states, and the site join-key pin reads the rule through the record.
3. The full suite exits 0 with no pin added or removed: 2062 passed, 4 skipped, and the goldens are
   unchanged.
4. `ruff check .` and `ruff format --check .` are clean at the pinned 0.17.6 binary, the worktree
   reads 121 files, and `python3 tools/check_documents.py` prints `Every document agrees with
   measurement.`
5. No work id names the piece in any code comment, docstring or printed string.
6. After the merge: `to-do.md` holds no piece the decisions of 2026-12-16 leave open, `backlog.md`
   holds no entry for the site order decision, and `agent-status.md` records the gate.

## References

- The decision: `backlog.md` (until this series lands) and `to-do.md`.
- The record: `src/site_data.py` — `SITE_ROW_FIELDS`, `SITE_ROW_ORDER_FIELDS`, `build_rows`,
  `parse_rows`.
- The merge: `src/codebase_state.py` — `JOIN_KEYS` and `merge_rows`, rule 4.
- The measurement: the six fixtures that name a site value, read through `tests/test_site_data.py`,
  and the golden set.

## Which document checks go green when

- Every check is green at every commit: this piece renames no pin, so no document claim moves, and the
  matrix-table, wording, count, entry-once and shape-table checks read material this piece does not
  touch. The §1 module-table check reads the six fields the site row keeps, and the claim check reads
  the pin names this piece moves, which keep their names.