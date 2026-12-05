# Acceptance criteria — the gate rule that reads the log forwarding blocks

Current task: piece 18C, the only piece for this commit, run in the `log-forwarding-gate` worktree. The piece writes
the gate rule that reads the printed log forwarding blocks against `resource_mapping.LOG_FORWARDING_SHAPE`, the pins
that hold each finding it can report, its `CHECK_ORDER` position, and its `docs/ARCHITECTURE.md` §4.6 entry with the
`docs/WATCHED_RULES.md` §13 index entry that links to it. This file states only the criteria for this task and holds
no rule, per `docs/WRITING_RULES.md` rule 3.

## Criteria

1. The rule is `sanity_checks.check_log_forwarding_blocks` and its check name is `log_forwarding_blocks`, the name
   `LOG_FORWARDING_TABLE.rule` already states. It reads the blocks through `resource_mapping.log_forwarding_path`,
   the lookup that reads `LOG_FORWARDING_TYPES` the other way, so the rule states no resource type of its own, and it
   states no field name of its own, because the table is the shape owner.
2. The rule reads the block through the one block reader (`sanity_checks.blocks`) and the one field reader
   (`import_blocks.fields_at`), the same two readers the other four table-reading gate rules use, so a printed block
   and a hand-written block are read the same way. The rule writes no reader and no helper of its own, and it reads
   the fields at the block's own level and not the `location` sub-block, because placement is `location_present`'s.
3. The `selects` choice is read by the one rule that reads it for all five tables, `_shape_choice_findings`, and the
   field and level findings come from `_shape_field_findings` and `_shape_level_findings`. For this table the choice
   is the whole value of the level, and both choice rows are levels under the entry row, because the entry row states
   no choice.
4. Findings, each a FAIL, one pin each in `tests/test_log_forwarding_blocks.py`, the module that owns this table's
   pins: a field the row does not declare; a value the reader reads differently from the shape the row states; the
   exactly-one choice a row states as `selects`, read at the level the walk enters, in both directions (more than one
   key, and none); an element inside a `[` container that states no name. Two findings cannot fire for this table and
   are stated as absences at their owner rather than pinned as findings: no row states a `selects` as an absence, so
   a level the table states no row for cannot be reached by the walk, and `sensitive` is empty for every row, so the
   sensitive rule cannot fire. The pins run offline on committed material: the table, the committed fixture, and the
   block text the pins hand to the rule.
5. `CHECK_ORDER` puts `log_forwarding_blocks` after `profile_blocks`, so the five shape-table rules stay in one
   group, and `run_checks` produces one result for it in that position. The position is held by the pin that reads
   the run, and `tests/test_data_file_gate.py::test_check_order_puts_the_data_rule_after_the_block_rules` reads the
   whole order, so that pin names the new position in the same commit.
6. Its `docs/ARCHITECTURE.md` §4.6 entry, and the `docs/WATCHED_RULES.md` §13 index entry that links to it, are
   added in the same commit as its pins, so no document names a pin that does not exist yet.
7. Claims that contradict the code are corrected in this commit: the pin that read `CHECK_ORDER` for the absence of
   this rule, the two claims that say the table's gate rule has no pin, the claim that the helper group serves four
   tables, the README §Testing entry for the module, and the pins that read the shape owners. The container row for
   `log-settings/profiles` is already `emitted` in `src/container_coverage.py` and in `docs/COVERAGE_MATRIX.md`, read
   by `tests/test_log_forwarding_blocks.py::test_the_container_row_names_the_provider_type`, so this piece moves
   nothing there and states no second claim about it.
8. No work id in a code comment, in help text, or in anything the binary prints, for the text this piece writes.
   Work ids already in comments on lines this piece does not write are left for a separate cleanup pass and are not
   changed here. The work id stays in the planning files and the commit message.
   Wording is plain and literal, no metaphor (`docs/WRITING_RULES.md` rule 6), and no document states a test count
   (rule 2).
9. Gate, measured single-threaded in the worktree with the pinned `ruff` 0.17.6: `ruff check .` reports no finding,
   `ruff format --check .` reports no finding, `python3 tools/check_documents.py` reports no finding, and
   `python3 -m pytest -p no:cacheprovider` exits 0. Each measurement is recorded in `agent-status.md`, and no
   measurement file is committed.
10. The tracking markdown is updated: `to-do.md` keeps a short record that the piece is complete and leaves 18D for
    the next piece, and `agent-status.md` records the position, the pins and the measurements.
11. One commit in the conventional-commits style (`commit.md`), with a body naming the rule, its `CHECK_ORDER`
    position, the pins added and the document entries. Nothing is pushed and nothing is merged back; the merge is
    part of the review.
