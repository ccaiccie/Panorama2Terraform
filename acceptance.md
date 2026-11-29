# Acceptance criteria

This file carries the record for the current task. Completed piece records live in the git history. The epic
records stay as pointers: Epic 13's rules are in `docs/INPUT_SHAPES.md`, and Epic 14's criteria are not restated
here because that epic still has open pieces in `to-do.md` and its decisions are in `docs/IMPORT_BINDING.md` §2.

## Piece, the owner of the pending shape row rule
(the current task, main, 2026-11-29; the `backlog.md` process-debt entry "Permanent rules have no owner document",
decided at `docs/INPUT_SHAPES.md` §3 rule 3, the owner of the shape-table rules, with the index entry in
`docs/WATCHED_RULES.md` §1)

### The decision

The rule already has an owner, so the pending vocabulary stays and the open process-debt row closes. Five facts,
each read from the code or measured on this tree.

1. **No row is pending today.** `src/input_shapes.py` holds 25 rows, read as data through `ast`: 25 held, 0 pending,
   and `pending_on` answers the empty string on every row. The pin that names the pending set as an absence is
   `tests/test_input_shapes.py::test_no_row_is_pending_so_the_pins_measure_every_row_through_an_owner_they_call`, and
   the row-shape pin `tests/test_input_shapes.py::test_the_table_is_data_with_one_row_shape` answers the same fact as
   part of its read.
2. **`pending_on` is live row data, not a leftover.** It is one of the eight `SHAPE_ROW_FIELDS`, every row carries a
   value for it, and three pins read it as data: the row-shape pin compares each row's field tuple with
   `SHAPE_ROW_FIELDS` and holds the two-word status vocabulary, the pending-absence pin reads `pending_on` as empty
   for every row, and `tests/test_input_shapes.py::test_the_module_states_no_rule_an_owner_states` holds the table
   module's exact definition set, which names `STATUS_PENDING`. Removing the word `pending` is a row-shape change, so
   the row-shape pin, the definition-set pin and the pending-absence pin move in the same commit, and the pin name
   every document cites would be renamed.
3. **`docs/INPUT_SHAPES.md` §3 rule 3 already states the rule, both halves.** It states that a pending row names the
   decision in §2 it waits for, or the piece that will give its rule an owner once the decision is taken, and that a
   pending row cannot be held by a decision alone because the pins read a held row only through an owner function they
   call. So the rule has an owner, and `docs/WATCHED_RULES.md` §23 cannot hold it: that section's own condition is
   that no owner document states the rule as a rule. The rule stays an index entry in §1, and §23 holds nothing.
4. **The vocabulary still has a use.** The table is the only place a shape the pins cannot measure can be recorded,
   and it is recorded with the reason it cannot be measured: a pending row shows its shape in bytes, names the piece
   that will give its rule an owner, and names no owner line. The facts that stay open for Epic 13 in `backlog.md` —
   the `--member` facts for an api run and the api read facts — are facts that need a live target, and a shape that
   needs one enters the table as a pending row. Removing the word `pending` would remove the only shape the table has
   for a rule with no owner, and would leave the reason a row cannot be held with no place in the table.
5. **Check 7 cannot hold this rule, so the decision is a document review.** Check 7 reads each row's
   `printed_line` and nothing else: measured 2026-11-29, no row line names the words `pending` or `piece`, so §3 rule
   3 is read by document review and the pin holds the pending half as an absence. Check 7 answers no finding on the
   current tree, and the wording written at §3 must keep that answer.

The choice is the first option: record the decision at `docs/INPUT_SHAPES.md` §3 rule 3, which is the owner the index
names, and close the open row. The second option, removing the pending vocabulary, would be a row-shape change, a pin
rename, and the removal of a rule its owner already states, so it is not taken.

### The evidence, read from the code and the tree before the piece

Measured 2026-11-29 on the tree at `5ad481d`, in `/tmp/opencode`:

- The shape table read as data through `ast`: `SHAPE_ROW_FIELDS` is eight fields (`shape`, `content`,
  `entry_point`, `printed_line`, `status`, `pending_on`, `measured_through`, `member`); `STATUS_HELD` answers `held`
  and `STATUS_PENDING` answers `pending`; 25 rows, 25 held and 0 pending, 16 rows that state a line, 9 accepted rows
  that state none, and `pending_on` empty on every row.
- The pins that read the pending half: `tests/test_input_shapes.py::test_the_table_is_data_with_one_row_shape` holds
  the two-word vocabulary and the pending row shape, so a pending row names no owner in `measured_through`;
  `tests/test_input_shapes.py::test_no_row_is_pending_so_the_pins_measure_every_row_through_an_owner_they_call` holds
  the pending set empty, `pending_on` empty on every row, and every row naming a function its owner defines;
  `tests/test_input_shapes.py::test_the_module_states_no_rule_an_owner_states` holds the table module's definition set
  as `SHAPE_ROW_FIELDS`, `STATUS_HELD`, `STATUS_PENDING` and `SHAPE_TABLE`.
- Check 7 reads only `printed_line`, at four words inside a quotation or a code span and six words anywhere in prose,
  so it reports a restated row and not rule wording. Measured on the current tree it answers no finding, and no row's
  line names the words `pending` or `piece`, so §3 rule 3 is not read by that check. Check 1 reads each pin claim as a
  name the module defines, so a pin rename moves every document that names the pin in the same commit.
- `docs/WATCHED_RULES.md` §1 already carries two entries for the pending half, one for a pending row stating no line
  and naming no owner, and one for the rule this piece decides. The second entry names `backlog.md` as holding an open
  decision, which is not true today: both §2 decisions are taken, and what `backlog.md` holds for Epic 13 is four
  facts that need a live target, none of them a decision a pending row waits for.
- `docs/WATCHED_RULES.md` §23 holds one row, the rule decided here, so the section holds nothing after the piece.
- `ruff check .` is clean at `py310` with the 120-character line length, and `ruff format --check .` answers 115
  files already formatted. `python3 tools/check_documents.py` reports no finding.
- The test set holds 1,233 test functions in 55 modules, which answer as 1,905 passed with the same 4 `tflint` skips
  on this machine, where `tflint` is absent, so 1,909 pins.
- `tests/golden` holds 87 `.tf` files and no data file, and the sha256 over the committed contents read through
  `git show` is `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708`, equal to the digest of the
  working set.

### Criteria

1. The decision is recorded at `docs/INPUT_SHAPES.md` §3 rule 3, the owner the index names: the rule is stated there,
   the vocabulary stays two words, the reason the field `pending_on` stays is stated with it, and the pin that reads
   the pending half as an absence is named. The sentence that check 1 and check 7 read is kept whole, so the pin claim
   sits at the end of the rule rather than inside it. §3 states no row wording, which check 7 reads.
2. `docs/WATCHED_RULES.md` §23 holds no open rule: the row closes, and the section states that a rule with no owner
   statement is identified there and not stated there. The §1 entry for this rule names its owner and the pin that
   holds it as an absence, and drops the claim that an open decision sits in `backlog.md`, because no shape decision
   is open.
3. No pin is added, renamed or changed, so no document that names a pin moves (`docs/WRITING_RULES.md` rule 3,
   check 1), and no row shape changes, so the row-shape pin is unchanged. `tests/test_layout.py` is unchanged, because
   no file enters an index.
4. `backlog.md` keeps no copy of the closed finding. The pending half is stated there as the current state: no row is
   pending, and the pin reads the half as an absence. The two `--member` facts and the api read facts stay open, and
   the facts that need a live target stay open.
5. `to-do.md` closes this piece and keeps no open process-debt item. `agent-status.md` holds the status, the links and
   the measurements, and states no rule. `README.md` §Testing is unchanged, because it names each module once and
   states no rule, and its statement that no row is pending stays true. `docs/README.md` is unchanged, because both
   documents it names keep their place.
6. Plain wording (`docs/WRITING_RULES.md` rule 6), no test count in a document (rule 2, check 5), no restated table
   row (rule 1, check 7), every test-name claim names a name the module defines (rule 3, check 1), no architectural or
   tactile metaphor, no marketing voice, no emoji, and no historical record in the markdown (rule 7), with completed
   detail removed from the tracking markdown (rule 9, owned by `AGENTS.md`). No committed archive fixture is added to
   `tests/fixtures/`, because the two byte checks read that directory as corpus material and a compressed stream is
   skipped by the read rule.
7. No committed golden byte moves: `tests/golden` holds no data file, only 87 `.tf` files, and the committed set is
   compared with the working set through `git show`. The gate runs single-threaded in one process with no parallel
   plugin, the measurements run in `/tmp/opencode`, no measurement file is committed, and no test reads a network.

### Measurement, 2026-11-29

Run in `/tmp/opencode`, single-threaded, offline, on the tree that holds this work. The gate: `ruff check .`,
`ruff format --check .`, `python3 tools/check_documents.py`, and `python3 -m pytest -p no:cacheprovider`, recorded
as one measurement in `agent-status.md`.

The pending half, read from the table as data before the piece: 25 rows, 25 held, 0 pending, `pending_on` empty on
every row, so the rule has no row to measure today and is held as an absence by
`tests/test_input_shapes.py::test_no_row_is_pending_so_the_pins_measure_every_row_through_an_owner_they_call`.

Check 7 after the piece: it answers no finding. It reads only a row's `printed_line`, at four words inside a
quotation or a code span and six words anywhere in prose, over the 31 markdown files it reads, so the decision written
at `docs/INPUT_SHAPES.md` §3 rule 3 is not a finding for that check and the guard stays the length. No row's line
names the words `pending` or `piece`, so the rule wording has nothing for check 7 to read, and the pin holds the
pending half as an absence. Measured 2026-11-29 in `/tmp/opencode`: 0 findings, and check 1 answers no finding for the
two pin claims written in the rule.

The golden set, read through `git show` against the working set: 87 committed `.tf` files and no data file, sha256
over the committed contents `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708`, equal to the digest of
the working set with no name or content differing between the two, so the piece moves no printed byte, because no pin
reads a document for the pending half.

The gate, measured 2026-11-29 single-threaded in one process with no parallel plugin, on the tree that holds this
work: `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 115 files,
`python3 tools/check_documents.py` reports no finding in 20.22 s, and `python3 -m pytest -p no:cacheprovider` exits 0
with 1,905 passed and the same 4 `tflint` skips, so 1,909 pins in 55 test modules, in 349.20 s. The passed and
skipped figures are read from a junit report written in `/tmp/opencode`, because the plain `-q` run on this machine
printed no summary line; the report answers 1,909 tests, 0 failures and 0 errors. No test file changed, so no pin was
added, renamed or changed, and no count moved against the measurement of the piece before this one. Run times on this
machine move between runs, so each figure here is one measurement, and `tflint` is absent here, which is why the 4
skips are the skips.
