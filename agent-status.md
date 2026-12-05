# Agent Status

## Current position (main, the log forwarding gate piece reviewed and merged, 2026-12-04)

The review of the `log-forwarding-gate` piece passes, and the branch merges into main by fast-forward, so main holds
the piece at `876c15c` and the review corrections at `6ddcc65`. Nothing is pushed, and the worktree is left in place.
The piece record the drafting agent wrote is kept below, unchanged.

- The quality bar, read from `REVIEW.md`: the rule is functional and fit for purpose. It reads the block through the
  one block reader and the one field reader, excludes the `location` sub-block, reads `selects` through the one choice
  helper, states no resource type and no field name the table declares, and produces one `CheckResult` at its
  `CHECK_ORDER` position, so it is the same shape as `check_filter_blocks` and `check_profile_blocks`. Its wording is
  plain and literal, the commit is in the conventional-commits style, and every claim that contradicted the tree is
  corrected, in the piece or at `6ddcc65`, so the review passes with four documentation corrections rather than
  failing.
- First note, the drafting agent's decision stands with one line corrected: the rule reaches the text a piece writes,
  and this piece wrote no work id outside the planning files and the commit message, so the lines that already carry
  work ids in comments are a separate pass. Measured on the tree that holds the piece: 25 `src/` modules and 56 test
  modules carry a work id in a comment or a docstring, over 1,821 lines, so no product piece can satisfy the rule.
  That pass is recorded in `backlog.md`, which is where tech debt lives, because `acceptance.md` holds one piece's
  criteria and no rule. One line could not stay: the `src/resource_mapping.py` comment on `LOG_FORWARDING_TABLE`
  stated that the table's `rule` field names the function piece 18C will write, which the tree contradicts, so the
  comment names `sanity_checks.check_log_forwarding_blocks`; the work id on the first line of that comment is left
  for the pass.
- Second note, no finding: the ten pins are all in `tests/test_log_forwarding_blocks.py`, which
  `docs/WATCHED_RULES.md` §13 names as the owner of this table's pins, and no two pins in the module hold the same
  fact, except the empty `sensitive`, which the schema pin measures against the pinned schema and the absence pin
  measures as the condition the rule needs. The whole-order pin in `tests/test_data_file_gate.py` holds a different
  rule, so that pair agrees. The §13 row that claimed the empty `sensitive` named the pin that reads the exception
  map, and that pin does not read it, so the row is split at `6ddcc65` and names
  `tests/test_log_forwarding_blocks.py::test_the_table_states_a_row_for_every_level_the_walk_enters`, and
  `docs/ARCHITECTURE.md` §4.13 rule 4 names both pins.
- Third note, the absence pin is a real test of the rule and not a restatement of the table: it reads the table
  through `sanity_checks.SHAPE_LEVELS`, the set the walk enters, so it holds the condition that makes the finding
  unreachable, and no block text can be written that reaches a level with no row under it. The entry-name pin hands
  the rule a block that states no name and reads the empty answer, so that reading is held through the rule.
- Fourth note, the precedent exists in the code: `check_profile_blocks` states no name check and reads only the
  fields the block states, so a profile block that states no name reports nothing, measured on a hand-written block.
  The documents state the entry-name rule for both tables, `docs/ARCHITECTURE.md` §4.12 and §4.13, and the reading
  that a block with no name reports nothing is stated where a pin holds it, at §4.6 for this table; no claim is added
  to §4.12, because no profile pin reads it.
- Fifth note, no finding: `log_forwarding_path` is `filter_path`, `certificate_path` and `profile_path` read the
  other way, and the rule is the same shape as the two rules that mirror them. The lookup pin is not circular: it
  reads the round trip from the table, answers `None` for a type the table does not state, and reads the rule's own
  string constants, so a rule that wrote `panos_log_forwarding_profile` as a constant fails it.
- Sixth note, taken as a change: `git show --stat` on `876c15c` holds no file under `tests/golden`, and the golden pin
  passes on the reviewed tree, so no golden byte moved, and `docs/COVERAGE_MATRIX.md` and `src/container_coverage.py`
  did not move, because the `log-settings/profiles` row reads `emitted`. Two documents still called the container
  report-only, `PLAN.md` §Epic 18 and `docs/ARCHITECTURE.md` §4.13, and both are corrected at `6ddcc65`. `README.md`
  §Post-run sanity gate and `docs/USAGE_GUIDE.md` §Post-run sanity gate hold gate tables that stop at
  `certificate_blocks`, so they name neither `profile_blocks` nor `log_forwarding_blocks`; that is recorded in
  `backlog.md`, because those tables restate the owner table and no pin reads their completeness.
- Gate, measured single-threaded on main after the corrections with the pinned `ruff` 0.17.6 read from
  `/tmp/opencode/ruff17venv`, because the binary on this machine answers 0.16.10: `ruff check .` reports no finding,
  `ruff format --check .` reports no finding on 120 files, `python3 tools/check_documents.py` reports no finding, and
  `python3 -m pytest -p no:cacheprovider` exits 0 with 2,043 passed and 4 skipped, so 2,047 pins in 58 test modules.
  The `tflint` pins skip on this machine. The ten pins exist in `tests/test_log_forwarding_blocks.py` and pass. No
  measurement file is committed.
- What the next drafting agent works on: `to-do.md` piece 18D, the full gate measurement and the tracking markdown,
  with the index names that are still open, and the two `backlog.md` items this review recorded, the work-id pass and
  the two gate-check tables.

## Piece record (the `log-forwarding-gate` worktree, piece 18C, the gate rule that reads the printed log forwarding blocks, 2026-12-04)

Piece 18C of Epic 18 is committed in the worktree on the branch `log-forwarding-gate`, on top of `06dd82c`. Nothing
was pushed and nothing was merged back, because the merge is part of the review (`REVIEW.md`). The piece is the gate
rule, its pins, its `CHECK_ORDER` position, and the document entries that name them; it decides nothing that
`docs/ARCHITECTURE.md` §4.13 already recorded.

- What landed: `sanity_checks.check_log_forwarding_blocks`, `log_forwarding_blocks` in `CHECK_ORDER` after
  `profile_blocks`, one `CheckResult` for it at the same position in `run_checks`, the header table row for it, and
  `resource_mapping.log_forwarding_path`, the lookup that reads `LOG_FORWARDING_TYPES` the other way, so the rule
  states no resource type of its own. The rule states no field name the table declares, reads the block through the
  one block reader and the one field reader, and reads `selects` through `_shape_choice_findings`, the helper that
  serves the five shape tables. No print rule changed, so no golden byte moved: `git status` reads `tests/golden`
  clean in the worktree.
- The pins, all ten in `tests/test_log_forwarding_blocks.py`, the module that owns this table's pins:
  `::test_the_rule_reads_the_block_through_the_gate_readers` (the two shared readers, and the rule writes no reader
  or helper of its own), `::test_the_type_row_lookup_is_the_table_read_the_other_way` (the lookup),
  `::test_the_gate_does_not_read_the_location_sub_block` (the placement excluded),
  `::test_the_entry_name_is_the_field_the_entry_row_declares` (the entry name read through the element rule, and the
  rule states no field name the table declares), and one pin per finding it can report:
  `::test_the_gate_refuses_a_field_the_row_does_not_declare`,
  `::test_the_gate_refuses_a_value_read_as_another_shape`,
  `::test_the_gate_reads_the_choice_at_the_level_the_walk_enters` (both directions of the choice),
  `::test_the_gate_refuses_an_element_that_states_no_name`. The two findings this table cannot reach are held as
  absences at the table by `::test_the_table_states_a_row_for_every_level_the_walk_enters`, and the position with the
  report order is held by `::test_the_gate_reads_the_run_and_reports_nothing`, which reads the report a real run
  wrote on the committed fixture. The pins are offline on committed material: the table, `tests/fixtures/log_settings.xml`,
  and the block text the pins hand to the rule.
- Claims corrected in this commit, because the piece contradicted them: the module docstring and
  `::test_the_table_object_is_the_route_the_owners_read`, which read `CHECK_ORDER` for the absence of this rule;
  `tests/test_protocol_object.py::test_the_table_is_the_only_shape_owner`, which stated no gate branch for a rule
  that now exists and held the owners without this rule; the `CHECK_ORDER` tuple and the four-shape-table wording in
  `tests/test_data_file_gate.py::test_check_order_puts_the_data_rule_after_the_block_rules`; the four-shape-table
  wording in `tests/test_profile_blocks.py`; the §4.6 gate row and entry, the §4.13 claims, the §13 index rows and
  the helper-group row in `docs/WATCHED_RULES.md` that said the group serves four tables; and the README §Testing
  entry for this module, which stated no gate pin. `docs/COVERAGE_MATRIX.md` and `src/container_coverage.py` did not
  move, because the `log-settings/profiles` row already reads `emitted`.
- Gate, measured 2026-12-04 single-threaded in the worktree with the pinned 0.17.6 binary, read from
  `/tmp/opencode/ruffdl/extracted/ruff-0.17.6.data/scripts/ruff` because the binary on this machine answers 0.16.10:
  `ruff check .` reports no finding in 0.14 s, `ruff format --check .` reports no finding on 120 files in 0.01 s,
  `python3 tools/check_documents.py` reports no finding in 23.58 s, and `python3 -m pytest -p no:cacheprovider`
  exits 0 with 2,043 passed and 4 skipped, so 2,047 pins in 58 test modules, in 374.84 s. The `tflint` pins skip on
  this machine. Ten pins are added, all in one module, so the module count is unchanged. Run times on this machine
  move between runs, so each figure here is one measurement, and no measurement file is committed.
- Decisions a reviewer should check. First, the work-id scope: no work id is in any text this piece wrote, and the
  work ids already in comments on lines this piece did not write are left for a separate cleanup pass, which is what
  `acceptance.md` criterion 8 now states. Second, the pins are placed in `tests/test_log_forwarding_blocks.py`,
  because `docs/WATCHED_RULES.md` §13 names that module as the owner of this table's pins, and the two pins that read
  the gate order there are the pins that name the position as well as the findings. Third, the two findings the rule
  cannot report are pinned as absences at the table rather than as findings, because no block the pins hand to the
  rule can reach them. Fourth, a block that states no name reports nothing, because `name` is a field the entry row
  declares and the field rule reads only the fields the block states; the entry-name pin holds that as the reading,
  not as a finding.
- Files this piece read: `DRAFT.md`, `REVIEW.md`, `PLAN.md`, `to-do.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `README.md` §Testing, `docs/ARCHITECTURE.md` §4.6, §4.9, §4.10, §4.12 and §4.13,
  `docs/WATCHED_RULES.md` §13, `docs/WRITING_RULES.md`, `tools/check_documents.py`, `src/sanity_checks.py`,
  `src/resource_mapping.py`, `src/import_blocks.py`, `tests/conftest.py`, `tests/fixtures/log_settings.xml`,
  `tests/test_log_forwarding_blocks.py`, `tests/test_profile_blocks.py`, `tests/test_certificate_blocks.py`,
  `tests/test_data_file_gate.py` and `tests/test_protocol_object.py`.
- What stays open for the next piece: 18D, the full gate measurement and the tracking markdown, with the index names
  that are still open.

## Previous position (main, the instruction markdown piece reviewed and merged, 2026-12-04)

The review of the `agents-instruction` piece passes, and the branch merges into main by fast-forward, so main holds
the split instruction set at `b016b8d` and the review corrections at `dd820cd`. Nothing is pushed, and the worktree is
left in place. The piece record the drafting agent wrote is kept below, unchanged.

- The quality bar, read from `REVIEW.md`: the piece is functional and fit for purpose, its wording is plain and
  literal, no code comment names a work id, the commit is in the conventional-commits style, and every claim that
  contradicted the tree was corrected in the same commit, so the review passes rather than failing.
- Gate, re-measured single-threaded on main after the review corrections, with the pinned 0.17.6 binary: `ruff check .`
  reports no finding, `ruff format --check .` reports no finding on 120 files, `python3 tools/check_documents.py`
  reports no finding, and `python3 -m pytest -p no:cacheprovider` exits 0 with 2,033 passed and 4 skipped, so 2,037
  pins in 58 test modules, in 300.89 s. The `tflint` pins skip on this machine, and the local binary answers 0.16.10,
  so the pinned binary was read from `/tmp/opencode/ruff17venv`. No measurement file is committed.
- The count rule and the index rule hold: no document states a test count, and the root index names every markdown
  file in the tree, `DRAFT.md` and `REVIEW.md` among them. `tools/check_documents.py` names both instruction files in
  the `MARKDOWN` and `DOCUMENT_MARKDOWN` sets, so the instruction files are read by the claim check and by the count
  rule.
- First reviewer note, taken as a change: `DRAFT.md` states no historical-record rule, so `src/write_path.py` rule 7,
  the `tests/test_write_path.py` docstring and `docs/MULTI_RUN_CODEBASE.md` §3 rule 6 name
  `docs/WRITING_RULES.md` rule 7, the document that states it. Taken at `dd820cd`.
- Second reviewer note, taken as a change: `docs/WATCHED_RULES.md` §1 names only `docs/ARCHITECTURE.md` §1.1 as the
  owner of the `tools/` test-path rule, because `DRAFT.md` states no rule a pin reads. Taken at `dd820cd`.
- Third reviewer note, the drafting agent's choice stands: the 13 `Files this piece read` lines and the one gate-size
  line in `agent-status.md` name `AGENTS.md` because each records what an earlier piece read, so they stay as they
  were written.
- Fourth reviewer note, no finding: the tree at `b016b8d` holds no `AGENTS.md`, and the `AGENTS.md => DRAFT.md` line
  `git show --stat` prints is that tool's similarity display for a pair it reads as 63% alike, not a claim about the
  tree. The commit message agrees with the tree.
- Two wording findings on the instruction files, recorded here and not changed, because those two files are the
  instructions as the user wrote them: `REVIEW.md` states "seperately" and "an coding agent", and `DRAFT.md` states
  "Please Use" inside a sentence and holds a trailing space after "epics and top-level features". A drafting pass
  that edits either file should fix these in its own commit.
- What the next drafting agent works on: `to-do.md` piece 18C, the gate rule that reads the printed log forwarding
  blocks against `LOG_FORWARDING_SHAPE`, with one pin per finding, its `CHECK_ORDER` position after
  `profile_blocks`, and its `docs/ARCHITECTURE.md` §4.6 entry, added in the same commit as its pin. Its criteria are
  written over `acceptance.md` before the piece begins, the piece runs in a worktree, and it is reviewed before
  merging back.

## Piece record (the `agents-instruction` worktree, the instruction markdown splits into two files, 2026-12-04)

The piece is committed in the worktree on the branch `agents-instruction`, on top of `0cddb49`, and nothing was
pushed or merged back, because the merge is part of the review (`REVIEW.md`). `AGENTS.md` is removed from the tree,
so the deletion is recorded in this commit. The instruction set is `DRAFT.md` for a drafting agent and `REVIEW.md`
for a reviewing agent; both files were already in the worktree as untracked files, so neither instruction file's
wording changed, and this commit is the commit that names them.

- What each instruction file owns, stated once: `DRAFT.md` owns the tracking markdown set (`PLAN.md`, `to-do.md`,
  `backlog.md`, `acceptance.md`, `agent-status.md`) and the rule that completed epic, phase, feature and task detail
  is removed from the tracking markdown after the work is committed, so `docs/WRITING_RULES.md` rule 9 links to
  `DRAFT.md`. `REVIEW.md` owns the rule that drafting happens in a worktree and is reviewed separately before
  merging back. `docs/README.md` gained one row for that rule, and the two rows that named `AGENTS.md` name the file
  that owns each rule.
- The pins this piece moves: `tests/test_layout.py::test_the_indexes_name_every_document_under_them`, which reads the
  name of every markdown file in the tree and is satisfied by the root index naming `DRAFT.md` and `REVIEW.md`. On
  the tree before the piece that pin read `AGENTS.md` as a name and failed; on the tree that holds the piece it reads
  the two instruction files and passes. No pin body changed, so no pin was added, renamed or removed: only the
  docstring, the comment above `INDEXES`, the `tests/test_write_path.py` docstring, and the `MARKDOWN` and
  `DOCUMENT_MARKDOWN` sets in `tools/check_documents.py` changed. The pin count is unchanged.
- Two decisions a reviewer should check. First, `src/write_path.py` rule 7, the `tests/test_write_path.py` docstring
  and `docs/MULTI_RUN_CODEBASE.md` §3 rule 6 name `DRAFT.md` for the rule that the tool holds no record of what it
  wrote, because `DRAFT.md` is the instruction markdown that owns the tracking set and the removal rule; the writing
  rule that states the historical-record rule is `docs/WRITING_RULES.md` rule 7, so those three claims could name
  rule 7 instead. Second, `docs/WATCHED_RULES.md` §1 names `DRAFT.md` as the second owner of the test-path rule; the
  rule itself is stated at `docs/ARCHITECTURE.md` §1.1, so `DRAFT.md` is named as the instruction file a drafting
  agent follows rather than as a module owner.
- The historical status entries below that name `AGENTS.md` are left as they were written: each records what an
  earlier piece read, not the current owner of a rule. Only the current-state claims were corrected.
- Files this piece read: `DRAFT.md`, `REVIEW.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`,
  `acceptance.md`, `commit.md`, `README.md` §Repository layout and §Testing, `docs/README.md`,
  `docs/WRITING_RULES.md`, `docs/GATE_AND_CI.md`, `docs/WATCHED_RULES.md` §1, `docs/MULTI_RUN_CODEBASE.md` §3,
  `docs/ARCHITECTURE.md` §1.1, `tools/README.md`, `tools/check_documents.py`, `tests/test_layout.py`,
  `tests/test_write_path.py`, and `src/write_path.py`.
- Gate, measured 2026-12-04 single-threaded in the worktree on the tree that holds this work: `ruff check .` reports
  no finding at `py310` with the 120-character line length in 0.069 s, read with the pinned 0.17.6 binary held
  outside the repository at `/tmp/opencode/ruff17venv`, because the binary on this machine answers 0.16.10;
  `ruff format --check .` reports no finding on 120 files in 0.019 s; `python3 tools/check_documents.py` reports no
  finding in 19.173 s; and `python3 -m pytest -p no:cacheprovider` exits 0 with 2,033 passed and 4 skipped, so 2,037
  pins in 58 test modules, in 385.77 s. `tflint` is absent on this machine, so its pins skip; no pin that runs an
  external command is read by this piece. Run times on this machine move between runs, so each figure here is one
  measurement, and no measurement file is committed.
- What stays open for the next agent: the review agent merges `agents-instruction`; the `tflint` pins skip on this
  machine; and Epic 18 pieces 18C and 18D are still open in `to-do.md`.

## Previous position (main, piece 18B landed, the table as data, the read, the print, the fixture, the golden and the pins, 2026-12-04)

Piece 18B of Epic 18 is committed, so its record lives in the git history. The decisions this piece read were
recorded by piece 18A at `docs/ARCHITECTURE.md` §4.13, so piece 18B decided nothing: it landed
`resource_mapping.LOG_FORWARDING_SHAPE` as a code table, `PanoramaParser.parse_log_settings` reading the container
through it, `TerraformGenerator.generate_log_forwarding_profiles` as the print site, the fixture extended in place,
the one golden file the print site writes, the pins in `tests/test_log_forwarding_blocks.py`, and the index and
document entries that name them. The gate rule `log_forwarding_blocks` is piece 18C, so `CHECK_ORDER` did not change,
no gate branch reads these rows, and the table's `rule` field holds only the name 18C will write the function under.
`backlog.md` gained no row. Every measurement below is offline, single-threaded and read in `/tmp/opencode`; no
measurement file is committed.

- The golden set, measured 2026-12-04: 88 `.tf` files, as filter_containers 9, kitchen_sink 62, sample 14 and
  single_unit 3, so the kitchen-sink case moved from 61 to 62 with the file the new print site writes, and no other
  golden byte moved. The corpus holds 72 `.xml` files, and `tests/conftest.py` (`CORPUS_ROWS`) holds 69 accepted,
  68 read and 3 refused, unchanged, because the fixture was extended in place and no fixture joined or left the set.
- The counts the pins hold, re-measured 2026-12-04 on the tree that holds this work: the count scope read through
  `entry_coverage.matrix_row_for` reads 49; the cross-check inside the run's own unit reads 16, and the planted-root
  case reads 17; the partial-run gate counts read 62 `.tf` files, 8 data files and 72 blocks; the same run reads
  41 FAIL and 17 WARN, and with the merged record 0 FAIL and 17 WARN; `OWNERSHIP.json` reads 69 rows and the merge
  holds 70; the run that writes blocks writes 85 files, 63 of them `.tf`, and 13 inside the directory its own set
  names, of which 10 stayed as the first run wrote them; the state coverage pair count reads 34 against 48 rows.
  Each pin that holds one of these figures names the date 2026-12-04.
- `terraform validate`, answered by `/usr/bin/terraform` v1.16.2 with the cached provider binary
  `terraform-provider-panos_v2.0.15` in workspaces built in `/tmp/opencode`, never in the repository root: the
  kitchen-sink golden as the bytes a run wrote answered Success in 0.579 s, and the unit directory the log forwarding
  fixture run wrote, which is the block whose two choice levels each hold the one key `selects` names, answered
  Success in 0.357 s.
- Gate, measured 2026-12-04 single-threaded on the tree that holds this work: `ruff check .` reports no finding at
  `py310` with the 120-character line length in 0.013 s, read with the pinned 0.17.6 binary held outside the
  repository at `/tmp/opencode/ruff17venv`, because the binary on this machine answers 0.16.10;
  `ruff format --check .` reports no finding on 119 files in 0.015 s; `python3 tools/check_documents.py` reports no
  finding in 11.282 s; and `python3 -m pytest -p no:cacheprovider` exits 0 with 2,033 passed and 4 skipped, so 2,037
  pins in 58 test modules, in 298.38 s. `tflint` is absent on this machine, so its pins skip, and Terraform here is
  1.16.2 while CI pins 1.16.7. Run times on this machine move between runs, so each figure here is one measurement.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `README.md` §Testing, `docs/README.md`, `docs/WRITING_RULES.md`, `docs/GATE_AND_CI.md`,
  `docs/WATCHED_RULES.md` §13, `docs/COVERAGE_MATRIX.md`, `docs/RESOURCE_MAPPING.md`, `docs/CODEBASE_ASSEMBLY.md`
  §9 and §14, `docs/ARCHITECTURE.md` §4.5, §4.6, §4.9, §4.10, §4.12 and §4.13, `tools/check_documents.py`,
  `src/resource_mapping.py`, `src/panorama_to_terraform.py`, `src/container_coverage.py`, `src/entry_coverage.py`,
  `src/sanity_checks.py`, `src/write_path.py`, `src/codebase_state.py`, `tests/conftest.py`,
  `tests/fixtures/log_settings.xml`, `tests/fixtures/kitchen_sink.xml`, `tests/golden`,
  `tests/test_profile_blocks.py`, `tests/test_parse_profiles.py`, `tests/test_protocol_object.py`,
  `tests/test_real_or_report.py`, `tests/test_coverage_matrix.py`, `tests/test_golden_files.py`,
  `tests/test_layout.py`, `tests/test_write_path.py`, `tests/test_round_trip.py`, `tests/test_unit_manifest.py`,
  `tests/test_sanity_gate.py`, `tests/test_codebase_state.py`, `tests/test_state_coverage.py`, and the provider
  schema measured at `/tmp/opencode/p18b/schema.json`.
- What stays open for the pieces that read this work: the gate rule that reads the printed blocks against the table,
  its `CHECK_ORDER` position after `profile_blocks`, its `docs/ARCHITECTURE.md` §4.6 entry added in the same commit
  as its pin, and the pins that read each finding of that rule (18C), and the full gate measurement with the tracking
  markdown (18D). The commit is the one that carries this record, on top of `e4a3e2d`, the previous piece; nothing
  was pushed.

## Previous position (main, piece 17C landed and Epic 17 complete, the doc-derived reads, 2026-12-03)

Piece 17C, the last piece of Epic 17, is committed, so Epic 17 is complete and its piece list lives in the git
history. The piece is two committed response files in `tests/responses/`, the pins that read them through the harness,
and the index and document entries that name them. No `src/` rule moved, so no golden byte moved, and the response
check keeps accepting success code 0 only.

- The two files, each named by the key-free identity hash `source_fetch.ApiRequest.cache_name()` answers for the
  request the pins read for it:
  - `521f6275e6288aea6cade597564895d1467414f0be36b01cf815e73ce80313a7.xml`, the built-in place read. The file gives
    the built-in name table a home: `result` holds the place element, and the entries inside it are doc-derived names,
    so the prolog states that they are not a built-in name table and the names stay on the live target. The committed
    read is the place read only, because the shape rule names no container inside the place (`backlog.md`).
  - `66a426ed75a948d0f3bf7003c2212b9e2d0a3f83c1b6b8809d9c42b5cf40c85a.xml`, a rulebase path read. It closes the shape
    half of the rulebase facts: `result` holds the element the path names, and inside it the entries are read in the
    order the file lists them, an order that is not the sorted order, so a pin can tell the file order from a name
    order. The rulebase word inside the identity is one doc-derived instance of the path segment, not the accepted
    value string, so the value half stays gated (F3.5).
  Each prolog states the shape it shows, the request identity, the entry name, and the content source as doc-derived
  and pending live verification rather than a measurement, names the condition its content cannot close, and names
  itself as harness bytes and test material rather than corpus material.
- The doc-derived rows are stated once, as `tests/conftest.py::doc_derived_rows`, because two modules read them: each
  row is the shape label and the request that names the file. `tests/test_api_requests.py` reads them through that
  table, and `tests/test_source_fetch.py` reads the response set as three parts through their owners, so no module
  states a row of its own. Both requests are outside the read set a path 2 run makes, so a run reads neither file and
  the path 2 pins read the same bytes as before.
- Pins added, each reading only the shape through an owner and naming the live condition:
  `tests/test_api_requests.py::test_each_doc_derived_prolog_names_the_shape_it_shows_the_request_that_produced_it_and_its_content_source`,
  `tests/test_api_requests.py::test_the_committed_predefined_read_shows_the_read_shape_and_names_no_live_fact`,
  `tests/test_api_requests.py::test_the_committed_rulebase_read_shows_the_read_shape_and_names_the_live_condition`, and
  `tests/test_api_requests.py::test_the_committed_rulebase_read_holds_its_entries_in_the_order_the_file_lists_them`.
  The shape is read through `source_fetch.names_element`, the place set through `container_coverage.is_scope_path` and
  `container_coverage.PREDEFINED_PLACE`, the definitions rule through `container_coverage.is_predefined`, and the
  entry naming and the order through `entry_coverage.EntryLedger.entries()` and `xml_input.ENTRY_SEGMENT`. Four pins
  are added, so the set moved from 2,009 pins in 57 test modules to 2,013 pins in 57 test modules.
- Documents that moved: `docs/ARCHITECTURE.md` §1.1 reads the response set as three parts and names the new table;
  `docs/API_CONVERSION_PATH.md` §4 shows the two rulebase rows and the built-in name table row as shape half closed by
  a committed response with the value half on the live target, and §5 names the new pins; `docs/WATCHED_RULES.md` §21
  gained the row for the new table; `docs/README.md` names the doc-derived label rule at its owner; `README.md` names
  every response file in the root index with no count, names the new table, and names the new pins in §Testing;
  `tools/check_documents.py` check 4 gained the rule that §1.1 names the new table;
  `tests/test_layout.py::test_the_indexes_name_every_document_under_them` reads the new table as one the harness holds;
  and the comment above `tests/conftest.py::PREDEFINED_PLACE_BODY` no longer claims that no committed response names a
  predefined path. No document states a count for the set, and no pin asserts that the root index names a pin.
- Gate, measured 2026-12-03 single-threaded on the tree that holds this work: `ruff check .` clean at `py310` with the
  120-character line length, `ruff format --check .` clean on 118 files, `python3 tools/check_documents.py` reports no
  finding, and `python3 -m pytest -p no:cacheprovider` exits 0 with 2,009 passed and the same 4 `tflint` skips, so
  2,013 pins in 57 test modules, in 274.85 s. The lint gate was read with the pinned 0.17.6 binary, the one
  `requirements.txt` names, held outside the repository at `/tmp/opencode/ruff17venv`; the binary on this machine
  answers 0.16.10. Run times on this machine move between runs, so each figure here is one measurement.
  `tests/golden` holds no data file and 87 `.tf` files, and the sha256 over the committed contents read through
  `git show` is `1fc6b7dedfd375a9d6573cf3dbb4839ca6c44939c66027d8a9ad5263930c2ca8`, equal to the digest of the working
  set: no golden byte moved, because no `src/` rule changed. The gate measurements were recorded in `/tmp/opencode`; no
  measurement file is committed.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `README.md` §Testing, `docs/README.md`, `docs/ARCHITECTURE.md` §1.1, `docs/API_CONVERSION_PATH.md` §2,
  §4, §5 and §9, `docs/API_DOCUMENTATION_AND_MOCKS.md`, `docs/WATCHED_RULES.md` §3 and §21, `docs/WRITING_RULES.md`,
  `docs/GATE_AND_CI.md`, `tools/README.md`, `pyproject.toml`, `requirements.txt`, `src/source_fetch.py`,
  `src/container_coverage.py`, `src/entry_coverage.py`, `src/rule_data.py`, `src/xml_input.py`, `tests/conftest.py`,
  `tests/test_api_requests.py`, `tests/test_source_fetch.py`, `tests/test_layout.py`,
  `tests/test_build_api_responses.py`, `tests/test_build_kitchen_sink.py`, `tools/build_api_responses.py`,
  `tools/check_documents.py`, `tests/responses/`, and the run output in `/tmp/opencode`; no measurement file is
  committed.
- What stays open, each needing its own decision before a piece can be written: the error-code data table, which
  `backlog.md` keeps open and no piece reads, so a code value inside a committed refusal file stays one instance read
  by a pin from the file; the four decisions that need a choice rather than a measurement, listed in `to-do.md`; and
  the value halves that stay gated on a live target (`backlog.md`, `docs/API_CONVERSION_PATH.md` §4): the F3.5 rulebase
  value, the position a live rulebase holds, the names inside the built-in place, the device serial, the
  command-to-element table, and the per-device variable override. The shape rule also names no container inside the
  built-in place, which is the shape the name-table read needs, so that stays recorded in `backlog.md`. The commit is
  the one that carries this record, on top of `ee245d2`, the previous piece; nothing was pushed.

## Previous position (main, piece 14B.3 landed, the read-through order for a bound unit, 2026-12-02)

Piece 14B.3, Epic 14, is complete and committed, so its record lives in the git history. The piece is pins and the
generated `README.md` wording: decision 8 (`docs/IMPORT_BINDING.md` §2, taken 2026-12-02) states that no name carries
both shapes and the emitted set wins, and the order already holds in the code, because `src/panorama_to_terraform.py`
reads the declaration index before the read-through branch in `_resolve_reference`, so no `src/` rule moved and no
golden byte moved.

- What the pins hold, `tests/test_data_blocks.py` group 9, the shape order for a unit that is both marked bound and
  declared read-through: `test_a_bound_unit_can_hold_both_shapes_for_two_names` (one unit holds both files, the import
  block names the resource block the run wrote for the same entry, and the two shapes name two different entries);
  `test_a_reference_in_a_bound_unit_resolves_each_name_to_the_shape_that_holds_it` (inside that unit one site reads an
  emitted name through the `resource` shape and a name outside the run through the `data` shape, and no site reads one
  name through both); `test_no_entry_name_carries_both_shapes_across_the_corpus` (the absence, read over the accepted
  corpus, with the pin asserting each shape has content so an empty comparison is not a pass); and
  `test_the_readme_for_a_bound_and_read_through_run_names_the_two_sets`, in the module's README group, which holds the
  two generated segments as fixed text and reads the block count as the content the run wrote. The module docstring
  gained rule 7 for the order.
- What the measurement answered before the pins were written, on committed material: 112 `data` blocks in the
  read-through scopes across the accepted corpus against 134 `resource` blocks in the same scopes, 30 unit directories
  hold both files, and no entry name appears in both shapes. The sample run shows the case at one unit,
  `production_dg_6ce3cc69`, which holds `imports.tf` and `read_through.tf` and has one reference to each shape;
  `dependency_wiring.xml` shows both shapes inside one reference list.
- How the pins read the facts, with no rule stated in the test set: the entry name for each shape through the one
  block reader and `entry_coverage.name_field`, the import row through `import_blocks.decode_id` by way of the gate's
  block reader, the declaration through `tests/conftest.py` (`record_rows`, `declaration_pairs`, `declaration_args`),
  and the unit set through `parts`. Three module helpers state no rule: `_declared_read_through`, `_shape_names`,
  `_units_with`. No pin calls a network or a binary, and no pin reads `tools/`.
- Documents that moved: `docs/IMPORT_BINDING.md` §2 decision 8 now names the pins, `docs/ARCHITECTURE.md` §4.7 gained
  the order for a bound unit and names the pins, and `README.md` §Testing gained the order rule for the module entry.
  The generated `README.md` template is unchanged, because its two segments already state the two sets: the file line
  names the entries the run emits inside a unit the declaration marks, and the label names blocks for names the run did
  not read.
- Gate, measured 2026-12-02 single-threaded on the tree that holds this work: `ruff check .` clean at `py310` with the
  120-character line length, `ruff format --check .` clean on 116 files, `python3 tools/check_documents.py` reports no
  finding in 11.55 s, and `python3 -m pytest -p no:cacheprovider` exits 0 with 1,989 passed and the same 4 `tflint`
  skips, so 1,993 pins in 56 test modules, in 314.09 s. The lint gate was read with the pinned 0.17.6 binary, the one
  `requirements.txt` names, held outside the repository at `/tmp/opencode/ruff17venv`; the binary on this machine
  answers 0.16.10 and reports nothing on the tree. Four pins are added, so the set moved from 1,989 to 1,993. Run times
  on this machine move between runs, so each figure here is one measurement. `tests/golden` holds no data file and 87
  `.tf` files, and the sha256 over the committed contents read through `git show` is
  `13fc804e52315760d7d93ac313ebab60b3b79b00558d2d3eb209be9d84c84409`, equal to the digest of the working set: no golden
  byte moved, because no golden holds a `README.md`.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `README.md` §Testing, `docs/README.md`, `docs/ARCHITECTURE.md` §4.3 and §4.7, `docs/IMPORT_BINDING.md`
  §2, `docs/GATE_AND_CI.md`, `docs/WATCHED_RULES.md`, `docs/WRITING_RULES.md`, `tools/check_documents.py`,
  `pyproject.toml`, `requirements.txt`, `src/import_blocks.py`, `src/entry_coverage.py`, `src/sanity_checks.py`,
  `src/resource_mapping.py`, `src/unit_manifest.py`, `src/panorama_to_terraform.py`, `tests/conftest.py`,
  `tests/test_data_blocks.py`, `tests/test_import_blocks.py`, `tests/fixtures/`, `tests/golden/`, and the corpus run
  output in `/tmp/opencode`; no measurement file is committed.
- What stays open, each needing its own decision before a piece can be written: the four decisions that need a choice
  rather than a measurement, listed in `to-do.md`; the built-in name table, which is the live condition for the
  read-through half and keeps the label rule; the blocked live facts (`backlog.md`, `docs/IMPORT_BINDING.md` §2
  decision 7); and 14B.2, blocked on the F3.5 rulebase value and the live rulebase position. The next piece is Epic 17
  piece 17A, the response builder, which `docs/API_DOCUMENTATION_AND_MOCKS.md` §5 measured as writable offline.
  The commit is the one on top of `39fe6fb`, the previous piece; nothing was pushed.

## Previous position (main, the planning pass recorded and piece 14C.3 landed, 2026-12-02)

Piece 14C.3, Epic 14, is complete and committed, so its record lives in the git history. It landed on the answers the
owner confirmed on 2026-12-02, and those answers are recorded at their owners.

- The six recorded decisions, and where each is recorded: the permanence of `imports.tf` at
  `docs/IMPORT_BINDING.md` §2 decision 9; the read-through order at decision 8, in the narrow form the owner accepted,
  that no name carries both shapes and the emitted set wins; the stale virtual-wire claim at
  `docs/COVERAGE_MATRIX.md` §Testing methodology, with the emit choice left open in `backlog.md`; the pattern
  measurement in `tests/conftest.py` closed as an accepted measurement with no pin; the lint pin move at
  `docs/GATE_AND_CI.md` §The tool pins and their owners; and the mocking record's epic number at
  `docs/API_DOCUMENTATION_AND_MOCKS.md` §5, which becomes Epic 17 and is named in `PLAN.md`.
- The boundary choice the owner took for fact 10: the import-block answer is held at its owner document as a
  measurement, with no check added, because a check that runs a binary needs a flag. The condition that held there
  before, that no pin could read it because a plan needs a device, is replaced: `terraform_data` answers the same
  behaviour with no device.
- The measurement, read on this machine on 2026-12-02 with Terraform 1.16.2 and no device, in
  `/tmp/opencode/importcore` and `/tmp/opencode/importcore2`, and no measurement file is committed: the first plan
  reports the resource as an import and names the block's `id` as the source; after the resource is in state the same
  configuration with the same block plans no change and prints only the refresh line, with no import count, no warning
  and no conflict. Measured on `terraform_data` and on `random_id`, so the answer is Terraform core and not a provider
  quirk. The panos provider cannot be measured this way here, because its local inspection mode refuses the file the
  run wrote and then panics on a read.
- What piece 14C.3 changed in the code: the generated `README.md` file-inventory line for `imports.tf` now names the
  blocks as the entries the run emits inside a unit the declaration marks, and states that a block applies on the run
  that writes it and plans no change after its resource is in state, so the file stays. The report rule that a run
  names the units it built is unchanged, and the rule at `docs/REPORTING_AND_ROUNDS.md` was not moved or restated. The
  wording is fixed text, so the pin reads it as data:
  `tests/test_import_blocks.py::test_the_readme_names_the_file_as_content_that_stays`, with the segment reader
  `tests/test_import_blocks.py::_wording`, which states no rule. One pin is added, so the set reads 1,989 pins in 56
  test modules.
- The lint pin moved with the finding it reported, in this commit: `requirements.txt` now pins `ruff==0.17.6`, and the
  one SIM102 finding that version reported, the nested `if` inside the `elif` in the mapping scan, is combined into
  one condition at `tests/test_state_coverage.py`. Measured 2026-12-02, both versions report nothing on the tree
  afterwards; the 0.17.6 reading was taken with that binary from outside the repository, because the binary on this
  machine answers 0.16.10. The test pin stays at 9.1.1.
- Gate, measured 2026-12-02 single-threaded on the tree that holds this work: `ruff check .` clean at `py310` with the
  120-character line length, `ruff format --check .` clean on 116 files, `python3 tools/check_documents.py` reports no
  finding, and `python3 -m pytest` exits 0 with 1,985 passed and the same 4 `tflint` skips, in 293.71 s. The recording
  pass measured the same four commands in 283.30 s before the piece pin was added, and run times on this machine move
  between runs, so each figure here is one measurement. `tests/golden` holds no data file and 87 `.tf` files, and no
  golden byte moved, because no golden holds a `README.md`.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `README.md`, `docs/README.md`, `docs/IMPORT_BINDING.md`, `docs/COVERAGE_MATRIX.md`,
  `docs/GATE_AND_CI.md`, `docs/REPORTING_AND_ROUNDS.md`, `docs/WRITING_RULES.md`, `docs/CODEBASE_ASSEMBLY.md`,
  `docs/API_DOCUMENTATION_AND_MOCKS.md`, `tools/check_documents.py`, `pyproject.toml`, `requirements.txt`,
  `tests/conftest.py`, `tests/test_import_blocks.py`, `tests/test_state_coverage.py`,
  `tests/fixtures/interfaces_ethernet.xml`, the Terraform import-block pages, and the panos provider source at
  `/home/ryan/external/terraform-provider-panos`.

## Previous position (main, the seventh security profile container read through the table, 2026-12-02)

Piece F16.1, Epic 16, is complete and committed, so the piece record lives in the git history and `to-do.md` holds no
Epic 16 piece list. The two facts that cannot be held through the measured reading are in `backlog.md`. The owner
document for the shape rules is `docs/ARCHITECTURE.md` §4.12, read through `src/resource_mapping.py`
(`PROFILE_SHAPE`, `PROFILE_TABLE`, `PROFILE_TYPES`, `PROFILE_PATHS`), and the index entry is `docs/WATCHED_RULES.md`
§13. The commit is the one on top of `02249c3`; nothing was pushed.

- What the table answers now: 298 rows and 1,004 fields, of which 255 rows are the seventh container and 43 are the
  six rows F15.1 landed. Ten rows state `selects`, six for the six containers and four for the seventh:
  `flood/tcp_syn` (`red`, `syn-cookies`, kept as `object` because the row also states `enable`),
  `net_inspection` (`predefined-rule`, `rule`), `scan/action` (the four action words), and `scan_white_list`
  (`ipv4`, `ipv6`, kept as `string_list` because the row also states `name`). `sensitive` is empty on every row.
- The two decisions the piece took, and the one the pins read: the entry row is keyed `zone-protection-profile`
  because that is the input element name and the export holds the entry outside the `profiles` group, so the row hangs
  at the top level while `PROFILE_TABLE.root` stays `profiles`; and `LOCATION_SCHEMA` states `ngfw` and `template` for
  the type with no `shared`, so the validating fixture entry sits in a template and the kitchen-sink shared entry stays
  as the record of what the run prints for a placement the type cannot carry. The key rule is that a `selects` key is
  the spelling the reader looks up: identity for a choice the export states as the element's text, and the `-` spelling
  the one name rule produces for a choice it states as an element under the level.
- What changed in the code: `parse_zone_protection_profiles` is gone, so `parse_security_profiles` reads the seven
  paths through `PROFILE_TABLE` and states no field name of its own, and `PARSE_ORDER`, `COUNT_LINES`, the report
  section and the generator argument for the category moved away with it. `_protocol_choice` now reads a level-word alternative from the
  holder in the branch that reads a child element, which is the half the profile case needs: before the change a level
  stated as an element under the level could not be read as a choice at all.
- What the pin module holds, `tests/test_profile_blocks.py`: the table against the live provider schema, the row scope,
  the choice rows as the levels `terraform validate` reads as exactly one, the seven `CONTAINER_TABLE` rows with
  `PROFILE_TYPES` as the same fact read the other way, the matrix rows as the entry rows, the parse read and the marks,
  the print and the print-site order rule, the choice print shape, the entry that prints no block, the gate order, the
  two-reader pin, the lookup pin, one pin per finding, the file and line pin, the `-` spelling pin, the placement pin
  for the type that declares no shared sub-block, and the golden run for the seven containers. Two pins are renamed for
  the seven rows, the report-line pin filters the template line, and the golden pins read two profile files for the
  seven entries.
- The pins that hold a count moved with the seventh row: ownership 68 to 69, the measured types with pairs 32 to 33,
  the round-trip count rows 47 to 48 and its findings 14 to 15, the gate blocks 70 to 71 and its WARN rows 15 to 16,
  the entry-coverage guards 64 to 63, and `tests/test_parse_profiles.py` gained one pin that reads the seventh path
  through the table, which replaced the pin that read the removed method.
- Gate, measured 2026-12-02 single-threaded in one process with no parallel plugin, on the tree that holds this work:
  `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 116 files,
  `python3 tools/check_documents.py` reports no finding, and `python3 -m pytest -p no:cacheprovider` exits 0 with
  1,984 passed and the same 4 `tflint` skips, so 1,988 pins in 56 test modules, in 284.75 s; the four commands run as
  one process took 5 min 18 s. `tflint` is absent here,
  which is why the 4 skips are the skips. Run times on this machine move between runs, so each figure here is one
  measurement. `tests/golden` holds no data file and 87 `.tf` files; the sha256 over the committed contents read
  through `git show` is `038ab858347fa3833c7fa6579a1b3c32666c5ec840b588d2483c29ebe711b549` against
  `1fc6b7dedfd375a9d6573cf3dbb4839ca6c44939c66027d8a9ad5263930c2ca8` for the working set, and the one file that differs
  is the kitchen-sink profile golden, which is the file this piece moved. `terraform validate` (Terraform 1.16.2,
  provider 2.0.15) answers `Success! The configuration is valid.` for the blocks both runs write. The measurements ran
  in `/tmp/opencode` and no measurement file is committed.
- Documents that moved for six becoming seven: `docs/ARCHITECTURE.md` §4.12, the §3.2 and §4.6 gate rows,
  `docs/README.md` §4.12 index row, `README.md` §Testing entry and the report-only list that named the category,
  `docs/RESOURCE_MAPPING.md`, `docs/USAGE_GUIDE.md`, `docs/WATCHED_RULES.md` §13, `docs/COVERAGE_MATRIX.md` §1, the
  generated README file-inventory line, and `backlog.md`, which keeps only the two open facts. The golden header stays
  `# Security profile containers (F15.1)`, because no pin reads header wording.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `README.md` §Testing, `docs/README.md`, `docs/ARCHITECTURE.md` §3.2, §4.6 and §4.12,
  `docs/COVERAGE_MATRIX.md` §1, `docs/RESOURCE_MAPPING.md`, `docs/USAGE_GUIDE.md`, `docs/WATCHED_RULES.md` §13,
  `docs/WRITING_RULES.md`, `tools/check_documents.py`, `pyproject.toml`, `src/resource_mapping.py`,
  `src/panorama_to_terraform.py`, `src/container_coverage.py`, `src/entry_coverage.py`, `src/sanity_checks.py`,
  `tests/conftest.py`, `tests/fixtures/security_profiles.xml`, `tests/fixtures/kitchen_sink.xml`, `tests/golden/`,
  `tests/test_profile_blocks.py`, `tests/test_parse_profiles.py`, `tests/test_real_or_report.py`,
  `tests/test_protocol_object.py`, `tests/test_property_coverage.py`, `tests/test_container_coverage.py`,
  `tests/test_coverage_matrix.py`, `tests/test_entry_coverage.py`, `tests/test_state_coverage.py`,
  `tests/test_codebase_state.py`, `tests/test_round_trip.py`, `tests/test_sanity_gate.py`, and
  `tests/test_site_data.py`.
- What stays open, each needing its own decision before a piece can be written: the two zone protection facts in
  `backlog.md`, the identity spelling a profile choice key holds, and the blocked live facts (`backlog.md`,
  `docs/IMPORT_BINDING.md` §2 decisions 7 and 8). The next piece is one of the open Epic 14 pieces or a process-debt
  item that can be decided offline.

## Previous position (main, the seventh security profile container, in progress, 2026-12-01)

Piece F16.1, `PROFILE_SHAPE` gains the zone protection entry row and its levels. Nothing was committed when this
record was written: `acceptance.md` and `to-do.md` held the piece record in the working tree, on `02249c3`.

- The first measurement was void and was stopped. It wrote `location = { shared = {} }`, which this type does not
  declare, so every call answered the location error instead of the level's own reading: `panos_zone_protection_profile`
  declares only `ngfw`, `template` and `template_stack`, and requires exactly one of the three, so a shared location is
  refused and hides the pair the rule needs. The 34 answers read before the stop are not the choice set. The results
  file is `/tmp/opencode/zpp_choice_results_invalid_location.txt`; the script now writes the `ngfw` sub-block,
  `/tmp/opencode/measure_zpp_choice.py`, and its results file is `/tmp/opencode/zpp_choice_results.txt`. The 148 levels
  with two or more fields are measured in one `terraform validate` call; a call with 40 resources measured 11 min 52 s
  on this machine, so the whole set is a multi-hour job, and `validate` on five resources answers in under a second.
- What the provider source says, read at tag `v2.0.15`
  (`https://raw.githubusercontent.com/PaloAltoNetworks/terraform-provider-panos/v2.0.15/internal/provider/zone_protection_profile.go`,
  resource schema from line 63560): 8 distinct `ExactlyOneOf` name groups, each written as a validator on every
  alternative with `path.MatchRelative().AtParent().AtName(...)`, at `flood/tcp_syn` (`red`, `syn_cookies`),
  `net_inspection` (`predefined_rule`, `rule`), `operator` (the five operator words), the `context` level under
  each operator word (64, 59, and one group of 49 read through `greater_than`, `less_than` and `range`),
  `scan/action` (the four action words), `scan_white_list` (`ipv4`, `ipv6`, written as a string validator on
  `ipv4`), and `location` (the three sub-blocks). A level that carries no group answers nothing: `flood` carries
  none, so the reading that looked like a choice for `flood` came from the `flood/tcp_syn` pair inside the same
  resource. The `mask` and `prefix` pair is a string validator on four fields of `equal_to/context`, which is not
  a choice the table can state because those levels also state `value`.
- The three readings the choice rule has to answer, and where they now stand: a level that refuses more than one
  alternative and refuses none is a `one_of` row; a level that refuses more than one but accepts none is an `object`
  row; and a level that states the entry name or another field beside its alternatives keeps the level word as its
  shape word and states the choice as part of the value, which is the reading `PROTOCOL_SHAPE` has for
  `protocol/ospfv3/auth_profile` and the reading `sanity_checks._shape_choice_findings` already reads. The pair
  answers for `flood/tcp_syn`, `net_inspection`, `scan/action` and `scan_white_list`; `and_condition/operator` answers
  only `Invalid Path Expression for Schema`, the provider's own path fault, for both readings even when the reading
  writes none of the four fields that carry the string validator, so those rows keep `selects` empty and the fact is in
  `backlog.md`. A block that prints one alternative at a context level validates, so the fixture states one alternative
  there.
- What pango says, `network/profiles/zoneprotection`: the entry, location and service files are read through the tree
  at `main`. The field-name rule needs no exception for this container: every provider key reaches the input element
  name through the one `-` spelling rule, checked by reading the `xml:"..."` tags in
  `/tmp/opencode/zpp_pango_entry.go` against the measured schema keys, which leaves only the location words. pango
  states `Operator`, `Context` and `ScanAction` as pointers to one alternative, so the input names the choice as a
  child element, not as the entry's text.
- The measurement scripts, kept in `/tmp/opencode` and not committed: `/tmp/opencode/measure_min.py` (each alternative
  as its smallest value, the level the error names credited), `/tmp/opencode/measure_pair.py` (the same pair written so
  a `[` level reads as a list), `/tmp/opencode/measure_context.py` and `/tmp/opencode/measure_net_inspection.py` for
  the two readings those two could not answer, and `/tmp/opencode/gen_zpp_rows.py`, which writes the table rows from the
  measured schema and the choice set and states `one_of` only when the choice is the whole value. The workspace that
  answers the readings is `/tmp/opencode/schemacheck7` and `/tmp/opencode/schemacheck9`; a workspace with no
  `.terraform` and no lock file answers "accepted" for every call, so the pinned provider is read through the copied
  cache.

## Previous position (main, the fourth shape table and its pins, 2026-12-01)

Epic 15 is closed, the pieces landed 2026-11-30 and the final gate run is the one below, so the piece records for
F15.1 to F15.6 live in the git history and the open profile facts are the zone protection facts in `backlog.md`.
`to-do.md` holds no Epic 15 piece list. The owner document for the shape rules is `docs/ARCHITECTURE.md` §4.12, read
through `src/resource_mapping.py` (`PROFILE_SHAPE`, `PROFILE_TABLE`, `PROFILE_TYPES`, `PROFILE_PATHS`), and the index
entry is `docs/WATCHED_RULES.md` §13.

- The two rules this piece adds to the shape reading rules: the choice read answers the element's text when the
  element has text and the child tag when it does not, so one rule reads the profile case and the case the other
  three tables have; and for a profile choice row the choice is the whole value, because the row states its
  alternatives as its own fields and no other field, which is why the walk can enter the choice level and read it
  there. The third rule is the entry the table cannot state: an entry with no value for its choice carries the
  reason the mapping cannot name a value for it, is marked for the report, and is not put in the printed list, so no
  block is written for it and the property scan counts it on the entry that holds it, because no row covers a level
  inside an entry. `sensitive` is empty for every profile row, so `VALUE_VARIABLES` gained no row, and the profile
  table states no exception map, because every profile field name reaches the input element name through the one
  `-` spelling rule. The first two rules hold as the whole-value reading for the six F15.1 rows; the seventh
  container shows the other half, because two of its rows state a field beside their alternatives and keep the level
  word, and its choice is read as an element under the level rather than as the element's text.
- What the pin module holds, `tests/test_profile_blocks.py` (24 pins, six groups): the table against the live
  provider schema, the row scope, the six choice rows as the levels `terraform validate` reads as exactly one, the
  six `CONTAINER_TABLE` rows with `PROFILE_TYPES` as the same fact read the other way, the matrix rows as the entry
  rows, the parse read and the marks, the print and the print-site order rule, the choice print shape, the entry
  that prints no block, the gate order, the two-reader pin, the lookup pin, one pin per finding, the file and line
  pin, the `-` spelling pin read on the fixture and on a real run, and the golden run for the six containers. The
  module states no profile row and no row shape, and it runs no `terraform validate` for a choice row, because the
  choice measurement is held as data and the ground for the choice is the row.
- What the first run answered, and what each pin needed: `name` is a field of the entry row so the parse-method pin
  reads the constants without the name rule; the fixture entry whose choice value is not one the row selects prints
  no block, so the two pins that read the choice print cannot read that entry; the report's header line is not a
  finding line, so the report pins filter it; `entry_coverage.name_field` answers the field name and the row states
  its shape word, so the entry-name pin compares the two and does not call one the other; the name finding fires
  before the choice finding at an element inside a `[` container, so the name pin holds one finding and the choice
  pin holds its own; the file and line pin reads every `.tf` file the gate read, so it filters to
  `security_profiles.tf`; the print-site pin reads the method source through `inspect.getsource`, which is indented,
  so `ast.parse` needs the dedented source; and the print pin compares the keys the run printed with the fields the
  parse kept for that entry, not with every field the row declares, because a level the input leaves empty prints no
  key. The second run answered no finding.
- What changed in the files: `src/resource_mapping.py` gained the table, the lookup, the path statement, the six
  `LOCATION_SCHEMA` rows, the six `EMITTED_TYPES` entries, the six `COVERAGE_MATRIX` rows and `SHAPE_TO_SCHEMA` now
  reads as the mapping for four tables. `src/panorama_to_terraform.py` gained the choice-as-text half of
  `_protocol_choice` and `_protocol_body`, and `parse_security_profiles` and `generate_security_profiles` read the
  six paths through the table and state no field name of their own. `src/container_coverage.py` lost the `inventory`
  destination kind and the six profile rows became `emitted` rows whose note names the provider type.
  `src/sanity_checks.py` gained `check_profile_blocks`, the `CHECK_ORDER` entry after `certificate_blocks`, the
  module doc row and the `run_checks` line. `src/entry_coverage.py` lost `inventory` from the two destination lists
  its docstrings state, because the kind is no longer a kind. `tests/fixtures/security_profiles.xml` gained body
  content for the six containers, and the vulnerability `rules` entry `rule-high` states `drop`, so the run covers
  five of the six choice rows and the pin splits between an alternative the row states as `block` and the one
  alternative it states as `string`. One golden content moved,
  `tests/golden/kitchen_sink/shared_45ca31c3/security_profiles.tf`. `README.md` §Testing gained the module entry,
  `docs/README.md` gained the profile row in the rule-owner table, `docs/ARCHITECTURE.md` gained §4.12 and the
  `profile_blocks` row in the §4.6 gate table, `docs/WATCHED_RULES.md` §13 reads as four tables with the profile
  pins, `docs/COVERAGE_MATRIX.md` §1 names the six rows as the F15.1 rows, `docs/RESOURCE_MAPPING.md` and `README.md`
  state zone protection as the category the table states no row for, and `backlog.md` closed the profile-body entry
  and the empty naming-context entry for the six categories.
- Gate, measured 2026-12-01 single-threaded in one process with no parallel plugin, on the tree that holds this
  work: `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 115
  files, `python3 tools/check_documents.py` reports no finding, and `python3 -m pytest -p no:cacheprovider` exits 0
  with 1,977 passed and the same 4 `tflint` skips, so 1,981 pins in 56 test modules, in 310.88 s. The passed and
  skipped figures are read from a junit report written in `/tmp/opencode`, because the plain `-q` run on this machine
  printed no summary line; the report answers 1,981 tests, 0 failures and 0 errors, and 56 test modules plus
  `tests/conftest.py` hold the 1,257 test functions the run reads. `tflint` is absent here, which is why the 4 skips
  are the skips. `tests/golden` holds no data file and 87 `.tf` files; the sha256 over the committed contents read
  through `git show` is `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708` against
  `038ab858347fa3833c7fa6579a1b3c32666c5ec840b588d2483c29ebe711b549` for the working set, and the one file that
  differs is the kitchen-sink profile golden. The choice measurement ran in `/tmp/opencode` (78 `terraform validate`
  calls, provider 2.0.15 read in `/tmp/opencode/schemacheck2`, Terraform 1.16.2) and no measurement file is
  committed.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `README.md` §Testing, `docs/README.md`, `docs/ARCHITECTURE.md` §1.1, §2.4, §3.2, §4.6, §4.9, §4.10,
  §4.11 and §4.12, `docs/COVERAGE_MATRIX.md`, `docs/RESOURCE_MAPPING.md`, `docs/USAGE_GUIDE.md`,
  `docs/WATCHED_RULES.md` §13, `tools/check_documents.py`, `src/resource_mapping.py`, `src/panorama_to_terraform.py`,
  `src/container_coverage.py`, `src/entry_coverage.py`, `src/sanity_checks.py`, `tests/conftest.py`,
  `tests/fixtures/security_profiles.xml`, `tests/fixtures/kitchen_sink.xml`, `tests/golden/`,
  `tests/test_profile_blocks.py`, `tests/test_filter_containers.py`, `tests/test_certificate_blocks.py`,
  `tests/test_layout.py`, and the pins that read the tables as owners in `tests/test_protocol_object.py`,
  `tests/test_property_coverage.py`, `tests/test_container_coverage.py`, `tests/test_coverage_matrix.py`,
  `tests/test_entry_coverage.py`, `tests/test_state_coverage.py`, `tests/test_codebase_state.py`,
  `tests/test_write_path.py`, `tests/test_unit_manifest.py`, `tests/test_data_file_gate.py`,
  `tests/test_parse_profiles.py`, `tests/test_round_trip.py` and `tests/test_sanity_gate.py`.
- What stays open, each needing its own decision before a piece can be written: the zone protection body fields,
  which landed the same day as this record and is the current position above; `network/virtual-wire` and
  `network/vlan`, which need a rule that reads a value from a place a row cannot name; the stale claim in
  `tests/fixtures/interfaces_ethernet.xml` that the provider has no virtual-wire resource type, which a
  documents-only piece can fix; and the blocked live facts in `backlog.md` and `docs/IMPORT_BINDING.md` §2
  decisions 7 and 8. Nothing was pushed.

## Previous position (main, the owner of the pending shape row rule, 2026-11-29)

The process-debt entry "Permanent rules have no owner document" is closed, so this piece's detail lives in the git
history and the decision is recorded at `docs/INPUT_SHAPES.md` §3 rule 3, the owner of the shape-table rules, with the
index entry in `docs/WATCHED_RULES.md` §1. `to-do.md` shows the piece closed and keeps no open process-debt item.

- The decision: the rule that a pending shape row names the piece that will give its rule an owner, so a decision
  cannot hold a row by itself, is already stated by its owner at `docs/INPUT_SHAPES.md` §3 rule 3, so the rule is an
  index entry in `docs/WATCHED_RULES.md` §1 and the open row in §23 closes. The pending vocabulary is not removed.
  The reason is that `pending_on` is a field of `SHAPE_ROW_FIELDS` that every row carries and three pins read as data,
  so removing the word `pending` would be a row-shape change that moves the row-shape pin in the same commit and
  renames the pin that reads the pending half as an absence, and it would remove a rule its owner states. The pending
  half also has a use, because the table is the only place a shape the pins cannot measure is recorded with the reason
  it cannot be measured, so a shape whose rule needs a fact a live target states enters the table as a pending row.
- What the table answers today, read as data through `ast`: 25 rows, 25 held and 0 pending, 16 rows that state a line
  and 9 that state none, `pending_on` empty on every row, `SHAPE_ROW_FIELDS` eight fields, and the two status values
  `STATUS_HELD` and `STATUS_PENDING`. The pins that read the pending half are
  `tests/test_input_shapes.py::test_the_table_is_data_with_one_row_shape`,
  `tests/test_input_shapes.py::test_no_row_is_pending_so_the_pins_measure_every_row_through_an_owner_they_call`, and
  `tests/test_input_shapes.py::test_the_module_states_no_rule_an_owner_states`, which holds the table module's
  definition set. No pin reaches a pending row as a live statement, because no row is pending, so the pending half is
  held as the table's row shape and as an absence.
- What changed in the files: `docs/INPUT_SHAPES.md` §3 gained the decision, the row field list gained the decision or
  the piece a pending row waits for with the field name `pending_on`, and the pin claim that was broken inside a
  sentence now sits at the end of the rule. `docs/WATCHED_RULES.md` §1 changed the pin two entries name: the entry for
  the pending row shape now names `tests/test_input_shapes.py::test_the_table_is_data_with_one_row_shape`, because the
  pending-absence pin reads `pending_on` as empty for every row and does not read `measured_through` as empty, and the
  entry for the rule decided here names `docs/INPUT_SHAPES.md` §3 rule 3 and the pending-absence pin, dropping the
  claim that an open decision sits in `backlog.md`. §23 holds no rule today, and the top of the document names §23 as
  the section that names the owner a rule should have. `backlog.md` closes its open half, and the shape-table pins
  entry states the pending half as the current state with the cost that a rule with no owner can enter the table only
  as a pending row. No pin was added, renamed or changed, so no pin claim moved; `README.md` §Testing and
  `docs/README.md` are unchanged, because both stay true. `tests/fixtures/` gained no archive file, because the two
  byte checks read that directory as corpus material and a compressed stream is skipped.
- Check 7, read on the tree that holds this work: no finding. It reads only a row's `printed_line`, at four words
  inside a quotation or a code span and six words anywhere in prose, over the 31 markdown files it reads, so the rule
  wording at `docs/INPUT_SHAPES.md` §3 rule 3 is read by document review and not by the check; no row's line names the
  words `pending` or `piece`. Check 1 answers no finding for the two pin claims written in the rule.
- Gate, measured 2026-11-29 single-threaded in one process with no parallel plugin, on the tree that holds this work:
  `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 115 files,
  `python3 tools/check_documents.py` reports no finding in 20.22 s, and `python3 -m pytest -p no:cacheprovider` exits
  0 with 1,905 passed and the same 4 `tflint` skips, so 1,909 pins in 55 test modules, in 349.20 s. The passed and
  skipped figures are read from a junit report written in `/tmp/opencode`, because the plain `-q` run on this machine
  printed no summary line; the report answers 1,909 tests, 0 failures and 0 errors, and 55 test modules plus
  `tests/conftest.py` hold the 1,233 test functions the run reads. No count moved, because no test file changed. Run
  times on this machine move between runs, so each figure here is one measurement, and `tflint` is absent here, which
  is why the 4 skips are the skips. No committed golden byte moved: `tests/golden` holds no data file, only 87 `.tf`
  files, and the sha256 over the committed contents read through `git show` is
  `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708`, equal to the digest of the working set with no
  name or content differing between the two. The measurements ran in `/tmp/opencode`, and no measurement file is
  committed.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `README.md` §Testing, `docs/README.md`, `docs/WRITING_RULES.md`, `docs/INPUT_SHAPES.md` §3,
  `docs/WATCHED_RULES.md` §1 and §23, `tools/check_documents.py`, `src/input_shapes.py`,
  `tests/test_input_shapes.py`, `tests/conftest.py`, `tests/test_layout.py`, and `tests/golden/`.
- What stays open, each needing its own decision before a piece can be written: the pattern measurement in
  `tests/conftest.py` that names corpus output counts as prose. The two `--member` facts for an api run and the api
  read facts are not process debt and stay open in `backlog.md`, each needing a live target. Nothing was pushed.

## Previous position (main, the set a pin sweep reads, and the stale run output in the root, 2026-11-29)

The process-debt item "Ignored run output in the root still carries the old pin strings" is closed, so this piece's
detail lives in the git history and the decision is recorded at `docs/GATE_AND_CI.md` "The tool pins and their owners",
the owner of the tool-pin rules, with the layout half read through `docs/ARCHITECTURE.md` §1.1. `to-do.md` never named
this item as a piece file and is unchanged. `README.md` is unchanged, because it states no rule about what a sweep
reads.

- The decision: a pin sweep reads the tracked set. Each tool pin reads its value through the owner
  `docs/GATE_AND_CI.md` names, and every owner in that table is a tracked file, so the set that carries a pin value is
  the set git tracks. The rule has no pin, because a pin reads a module or a test and a sweep is a measurement a
  person runs, so the set is stated at the owner and read by the person who runs the sweep. `docs/ARCHITECTURE.md`
  §1.1 owns the rule that no run output is committed, so the strings an ignored run output directory carries are read
  by no rule, and a whole-tree count can report a file that no pin and no check reads. The rule also states that a run
  output directory is not read by a sweep, so a stale one in the working tree is a local cleanup and not a gate
  finding.
- What the measurement showed before the piece, text files only. For the current pin values (2.0.15 and `>= 1.16`)
  the tracked read answers 39 files and the whole-tree read answers the same 39, so an ignored file gains nothing for
  the current values. For the old strings (2.0.14 and `>= 1.14`) the tracked read answers 45 files against 51 for the
  whole tree, so the difference an ignored file makes is 6, all of them under `terraform_example/`. Eight markdown
  documents state a pin value, and the 24 `.tf` files carry the value as the pin itself: 17 golden `provider.tf`, 6
  golden `actions.tf`, and `tests/tflint/probe.tf`; the value is also stated at the owners `src/commit_actions.py`, the
  `terraform-gate` workflow job, and `requirements.txt`.
  `tests/test_layout.py::test_the_indexes_name_every_document_under_them` reads the markdown names through
  `REPO_ROOT.rglob("*.md")`, so it read 32 tracked documents and 5 ignored markdown files, and answered no finding,
  because each ignored file is named `README.md` and the root index names that name.
  `tools/check_documents.py` reads a fixed set, so no ignored markdown file is read by check 1, check 5, check 6 or
  check 7, and check 3 reads the tracked files at commit `ac7609e`, which this decision does not change. No pin and no
  check were added, because a pin cannot hold the set a person reads.
- What was removed from the working tree, as a local action: `terraform_example/`, 28 files, verified ignored through
  `git check-ignore` at `.gitignore` line 36 and verified to hold no tracked file through `git ls-files`. It held run
  output for two unit directories, the provider cache under `.terraform/`, the two `.terraform.lock.hcl` files, the
  generated `README.md`, the report files and the record files, with the stale strings 2.0.14 and `>= 1.14` in the two
  `provider.tf` files, in `actions.tf`, in the two lock files and in the generated `README.md`. `panorama_cache/` was
  left in place: 5 cached API responses, fetched customer data, named by `.gitignore` line 39, two of which answer the
  same names as committed responses in `tests/responses/` and three of which are additional fetched entries.
  `terraform_output/` was left in place: 9 files, run output from a demonstration run. No removed file is part of the
  commit, so the commit holds the document changes only.
- What changed in the files: `docs/GATE_AND_CI.md` gained rule 6 in "The tool pins and their owners", the set a pin
  sweep reads, why that set is the tracked set, and the fact that the rule has no pin. `docs/ARCHITECTURE.md` §1.1
  gained the layout half, that an ignored run output directory holds local material and no index names a file inside
  it, and that the pin that holds the index rule reads names across the whole tree, so an ignored markdown file enters
  the set that pin reads without being a document under an index. `tools/README.md` gained the set the document-review
  checks read and names the owner of the sweep set. `backlog.md` keeps no copy of the closed finding.
  `docs/WRITING_RULES.md` rules 2 and 4 are unchanged. No pin, no check and no test file changed, so the pin count and
  the test module count stayed as measured in the piece before this one, and
  `tests/test_layout.py::test_the_indexes_name_every_document_under_them` is unchanged. No index gained a name.
- Gate, measured 2026-11-29 single-threaded in one process with no parallel plugin, on the tree that holds this work
  after `terraform_example/` was removed: `ruff check .` clean at `py310` with the 120-character line length,
  `ruff format --check .` clean on 115 files, `python3 tools/check_documents.py` reports no finding in 16.61 s, and
  `python3 -m pytest -p no:cacheprovider` exits 0 with 1,905 passed and the same 4 `tflint` skips, so 1,909 pins in
  55 test modules, in 453.17 s. No count moved, because no test file changed. Run times on this machine move between
  runs, so each figure here is one measurement, and `tflint` is absent here, which is why the 4 skips are the skips. No
  committed golden byte moved: `tests/golden` holds no data file, only 87 `.tf` files, and the sha256 over the
  committed contents read through `git show` is
  `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708`, equal to the digest of the working set with no
  name or content differing between the two. The measurements ran in `/tmp/opencode`, and no measurement file is
  committed.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `README.md` §Testing and §Repository layout, `docs/README.md`, `docs/WRITING_RULES.md`,
  `docs/ARCHITECTURE.md` §1.1, `docs/GATE_AND_CI.md`, `docs/LICENSING.md` for the pinned commit,
  `docs/WATCHED_RULES.md` §23, `tools/README.md`, `tools/check_documents.py`, `tests/test_layout.py`,
  `tests/test_sanity_gate.py`, `tests/conftest.py`, `tests/golden/`, `pyproject.toml`, `requirements.txt`,
  `.gitignore`, `terraform_example/` before the removal, and `panorama_cache/`.
- What stays open, each needing its own decision before a piece can be written: the pattern measurement in
  `tests/conftest.py` that names corpus output counts as prose, and the pending shape row that names the piece that
  will give its rule an owner. Nothing was pushed.

## Previous position (main, the document review as a CI step, 2026-11-29)

The process-debt item "The document rules are enforced outside the gate" is closed, so this piece's detail lives in
the git history and the decision is recorded at `docs/GATE_AND_CI.md`, the owner of the gate and CI rules.
`to-do.md` names neither the script nor the workflow file as a piece file, and it keeps only the open process-debt
item, the pending shape row recorded at `docs/WATCHED_RULES.md` §23.

- The decision: the document review becomes a CI step, in the `document-review` job of
  `.github/workflows/python-tests.yml`. The reason is that the gate already holds tool runs that are not pins:
  `ruff check .` and `ruff format --check .` read the tree and exit non-zero on a finding, and no pin holds either.
  A step that runs `tools/check_documents.py` enforces the claim rule, the matrix parity, the no-test-count rule and
  the once-naming rule in the same shape, so those four rules stop being read only when a person runs the script.
  `docs/WRITING_RULES.md` rule 4 does not move, because a CI step is not a pin and the test set still does not read
  the script. The gate stays the three commands `AGENTS.md` names, so gate size rule 5 still keeps a document-review
  result separate from a pin result, and the new section keeps that separation on the CI line.
- How it reports: by exit code. The script prints one line per finding and exits 1 when it prints any, so a wording
  edit that breaks a writing rule fails that step. The script writes no file and calls no network.
- What it needs: a checkout with the full history. Check 3 reads `git blame`, `git ls-tree`, `git show` and `git log`
  at commit `ac7609e`, the commit `docs/LICENSING.md` names, and `actions/checkout@v4` fetches only the tip commit at
  its default depth of 1, so a shallow checkout has no commit for that check to read and breaks it. Measured
  2026-11-29 in `/tmp/opencode`: a depth-1 clone answers 28 findings in 4.43 s, all of them from check 3, and exits
  1; a full clone at
  `fetch-depth: 0` answers no finding in 6.35 s. Checks 1, 2, 4, 5, 6 and 7 read files, so the depth does not change
  what they read. The job installs no package, because the script reads only the standard library, and it names
  `python-version: '3.12'`, one of the four leg values the workflow already names, so the workflow states no Python
  level beyond the legs. No other job needs the full history.
- No pin reads the workflow file, so the job, its step and its checkout depth move by hand. No pin is added, renamed
  or changed, and no test reads the workflow file, so the pin count and the test module count stayed as measured in
  the piece before this one, and
  `tests/test_layout.py::test_the_indexes_name_every_document_under_them` is unchanged. No index gained a name,
  because no file entered an index.
- What changed in the files: the `document-review` job was added to the workflow, with `fetch-depth: 0` and no
  install step. `docs/GATE_AND_CI.md` gained the section "The document-review step", gate size rule 5 was rewritten
  to state the new position, and the rule that a rule with no pin is recorded as a rule a person follows gained the
  CI step as the other shape it can take. `tools/README.md` stopped stating that a wording edit is not a CI failure,
  because the step now reports a finding as a CI finding, and names the CI step and its owner.
  `tools/check_documents.py` changed only its docstring, which no pin reads: it no longer states that the script is
  not part of the gate.
  `docs/README.md` names the document-review step in the two rows that describe `docs/GATE_AND_CI.md`. `README.md` is
  unchanged, because its statement that the document-wording checks are not pins stays true and it states no CI rule
  of its own, and `docs/WRITING_RULES.md` rule 4 is unchanged. `backlog.md` keeps no copy of the closed finding. No
  test file changed.
- Gate, measured 2026-11-29 single-threaded in one process with no parallel plugin, on the tree that holds this
  work: `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 115
  files, `python3 tools/check_documents.py` reports no finding in 19.93 s, and
  `python3 -m pytest -p no:cacheprovider` exits 0 with 1,905 passed and the same 4 `tflint` skips, so 1,909 pins in
  55 test modules, in 505.80 s. No count moved, because no test file changed, and the pin that holds the index rule,
  `tests/test_layout.py::test_the_indexes_name_every_document_under_them`, is unchanged. Run times on this machine
  move between runs, so each figure here is one measurement, and `tflint` is absent here, which is why the 4 skips
  are the skips. No committed golden byte moved: `tests/golden` holds no data file, only 87 `.tf` files, and the
  sha256 over the committed contents read through `git show` is
  `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708`, equal to the digest of the working set with no
  name or content differing between the two. The measurements ran in `/tmp/opencode`, and no measurement file is
  committed.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `README.md` §Testing and §Repository layout, `docs/README.md`, `docs/WRITING_RULES.md`,
  `docs/ARCHITECTURE.md` §1.1, `docs/GATE_AND_CI.md`, `docs/LICENSING.md` for the pinned commit, `tools/README.md`,
  `tools/check_documents.py`, `tests/test_layout.py`, `tests/test_api_requests.py`, `tests/conftest.py`,
  `.github/workflows/python-tests.yml`, and `tests/golden/`.
- What stays open, each needing its own decision before a piece can be written: the pattern measurement in
  `tests/conftest.py` that names corpus output counts as prose, and the pending shape row that names the piece that
  will give its rule an owner. The pin-sweep file set (`terraform_example/` and `panorama_cache/`) is a separate
  piece and was not decided here. Nothing was pushed.

## Previous position (main, the two tool-config decisions, 2026-11-29)

The two process-debt items are closed, so this piece's detail lives in the git history and the decisions are
recorded at `docs/GATE_AND_CI.md`, the owner of the gate and CI rules. `to-do.md` names neither file as a piece file.

- Part 1, the hook config: the file is removed, so the gate statement stays with its owners and no file denies a
  gate command. The four facts the decision rests on are recorded at `docs/GATE_AND_CI.md` gate size rule 7 and
  "The tool pins and their owners" rule 5: a hook config marks a smaller run as the default and writes files, so it
  cannot be the run gate size rule 1 states; its pin has no owner, because `pre-commit` is pinned in no file; the
  format pass its comment waited for is not outstanding, because the whole tree reads as already formatted; and the
  tool-config files the layout states are `pyproject.toml` and `requirements.txt`, so a third could not enter the
  layout without changing that rule.
- Part 2, `requirements.txt`: no entry is added. Its two lines are package pins and none of the four tool pins has
  its owner there, so an entry would state a version outside its owner. No pin reads the file, so a package pin
  moves by hand as the Python floor and the CI legs do; its reader is the CI install step, which is not a pin, so no
  reader is added. The table in "The tool pins and their owners" gained the package pins as a row with the file as
  their owner and no test reading them, and `docs/COVERAGE_MATRIX.md` is the only document that states the two
  values, naming the file it reads them through.
- No pin reads a tool-config file, so no pin changed: the pin count, the test module count, the fixture names and
  every test claim in a document stay as measured in the piece before this one, and
  `tests/test_layout.py::test_the_indexes_name_every_document_under_them` is unchanged. No index gained a name,
  because the root index names the two tool-config files it already names.
- Gate, measured 2026-11-29 single-threaded in one process with no parallel plugin, on the tree that holds this
  work: `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 115
  files, `python3 tools/check_documents.py` reports no finding in 10.27 s, and
  `python3 -m pytest -p no:cacheprovider` exits 0 with 1,905 passed and the same 4 `tflint` skips, so 1,909 pins in
  55 test modules, in 272.76 s. `tflint` is absent here, which is why the 4 skips are the skips. No committed golden
  byte moved: `tests/golden` holds no data file, only 87 `.tf` files, and the sha256 over the committed contents
  read through `git show` is
  `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708`, equal to the digest of the working set with no
  name or content differing between the two.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `README.md` §Testing and §Repository layout, `docs/README.md`, `docs/WRITING_RULES.md`,
  `docs/ARCHITECTURE.md` §1.1, `docs/GATE_AND_CI.md`, `docs/COVERAGE_MATRIX.md`, `docs/USAGE_GUIDE.md`,
  `docs/WATCHED_RULES.md` §23, `tools/check_documents.py`, `tests/conftest.py`, `tests/test_layout.py`,
  `pyproject.toml`, `requirements.txt`, `.pre-commit-config.yaml`, `.github/workflows/python-tests.yml` and
  `tests/golden/`.
- What stays open, each needing its own decision before a piece can be written: the pattern measurement in
  `tests/conftest.py` that names corpus output counts as prose, and the pending shape row that names the piece that
  will give its rule an owner. Nothing was pushed.

## Previous position (main, the fixture name each test module states for its own fact, 2026-11-29)

The process-debt item "the pair's two names are still stated inside the three modules, for facts of their own" is
closed, so this piece's detail lives in the git history and `to-do.md` keeps only the item that still needs a
decision.

- The decision, recorded at `docs/MULTI_RUN_CODEBASE.md` §5 rule 1 with the rule stated once at
  `docs/ARCHITECTURE.md` §1.1 as the other half of the import rule: the committed pair is a fact more than one test
  module reads, so its two names stay in `tests/conftest.py` (`CODEBASE_FIXTURE` and `RUN_FIXTURE`), and a name that
  measures one run is that module's own fact, so it stays inside the module that defines it. Each of the three names
  is defined in one module and read only by that module's pins, so no name moved into `tests/conftest.py`.
- What holds a name without reading document wording (`docs/WRITING_RULES.md` rule 4): the pin that runs the name
  measures the fact the name names, so a change to the name moves that pin's measurement in the same commit; check 1
  reads each claim written at the owner as a name the module defines, so the three names are held as names. Check 4
  gained no phrase, so no sentence became unparaphrasable, which is the debt the "Checks read an exact phrase" entry
  records. `tests/test_layout.py::test_the_indexes_name_every_document_under_them` is unchanged, because no new
  document or name enters an index.
- A fixture name cannot become table data: `tests/test_input_shapes.py::test_no_row_names_a_file_name_or_a_fixture`
  refuses a row that names a fixture, so no table gained a row, and no pin reads a test module for a fixture name, so
  no pin was added.
- What changed in the code: `tests/test_data_file_gate.py::test_the_data_rule_reads_a_merged_record_through_the_same_reader`
  was the only place a test module stated the pattern by name, so it reads the pair through `tests/conftest.py`
  (`CODEBASE_FIXTURE`, `RUN_FIXTURE`, `partial_run`) and the merged record through `write_merged_records` instead of
  building a merged row in the pin body, and keeps its own measurement: each row reads back as itself through
  `parse_rows`, no finding, and the count 8. That module no longer imports `codebase_state`, so the comment in
  `tests/conftest.py` that names the test modules reading `codebase_state.JOIN_KEYS` names one module. Each name that
  stays with its module gained a comment at the definition, and the pin in `tests/test_sanity_gate.py` that holds
  three single runs now states that its fixtures and unit counts are that pin's own measurement.
- The claims at the owner: `docs/MULTI_RUN_CODEBASE.md` §5 rule 1 names
  `tests/test_data_file_gate.py::KITCHEN`, `tests/test_round_trip.py::KIND_FIXTURE`,
  `tests/test_round_trip.py::PROPERTY_SCAN_FIXTURE`, and
  `tests/test_sanity_gate.py::test_for_a_single_run_the_run_set_and_the_record_set_are_the_same_set`.
  `docs/WATCHED_RULES.md` gained no row, because the rule now has an owner statement, and its §23 table keeps only
  the pending shape row. `README.md` §Testing is unchanged, because it names each module once and states no rule.
- Gate, measured 2026-11-29 single-threaded in one process with no parallel plugin, on the tree that holds this work:
  `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 115 files,
  `python3 tools/check_documents.py` reports no finding in 9.73 s, and `python3 -m pytest -p no:cacheprovider` exits
  0 with 1,905 passed and the same 4 `tflint` skips, so 1,909 pins in 55 test modules, in 315.34 s. No count moved
  against the 2026-11-29 measurement of the printed fixture set piece, because one pin body changed and no pin was
  added or renamed: 30 pins in `tests/test_data_file_gate.py`, 41 in `tests/test_round_trip.py`, and 52 in
  `tests/test_sanity_gate.py`. The two ruff reads answered from their cache in under 0.1 s each. Run times on this
  machine move between runs, so each figure here is one measurement, and `tflint` is absent here, which is why the
  4 skips are the skips. No committed golden byte moved: `tests/golden` holds no data file, only 87 `.tf` files, the
  sha256 over the committed contents read through `git show` is
  `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708`, equal to the digest of the working set with no
  name or content differing between the two, so the pin change moves no printed byte and no report byte.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `README.md` §Testing, `docs/README.md`, `docs/WRITING_RULES.md`, `docs/ARCHITECTURE.md` §1.1,
  `docs/WATCHED_RULES.md` §2, §21 and §23, `docs/MULTI_RUN_CODEBASE.md` §5, `tools/check_documents.py`,
  `tests/conftest.py`, `tests/test_layout.py`, `tests/test_input_shapes.py`, `tests/test_data_file_gate.py`,
  `tests/test_round_trip.py`, `tests/test_sanity_gate.py`, `tests/test_codebase_state.py`,
  `tests/test_reference_edges.py`, `tests/test_unit_manifest.py`, `tests/test_api_path.py`,
  `tests/test_build_kitchen_sink.py` and `tests/golden/`.
- What stays open, each needing its own decision before a piece can be written: the pattern measurement in
  `tests/conftest.py` that names corpus output counts as prose, and the pending shape row that names the piece that
  will give its rule an owner. Nothing was pushed.
- The next piece: one of the two open process-debt items above, each of which is decidable offline, or piece 14C.3,
  permanence, which needs the live measurement.

## Previous position (main, the size of the printed fixture set as one table, 2026-11-29)

The process-debt item "the printed fixture set is stated as prose, so no pin holds its size" is closed, so this
piece's detail lives in the git history and `to-do.md` keeps only the item that still needs a decision.

- The decision, recorded at its owner `tests/conftest.py` (`corpus_fixtures`, the test-set fact
  `docs/WATCHED_RULES.md` §2 names): the size of the printed fixture set is data in one table, `tests/conftest.py`
  (`CORPUS_ROWS`), one row per fact with the fields the table states, read as data by the pin that holds it, following
  `tests/conftest.py::SCAN_ROWS` and `src/container_coverage.py` (`PRINTING_KINDS`). The size becomes data a pin holds
  rather than stopping being stated anywhere, because a pin that derives the set through the read rule cannot hold a
  number it only computes, so the number needs a stated value to be held against.
- Which pin holds the number:
  `tests/test_build_kitchen_sink.py::test_the_read_set_is_the_set_the_corpus_pins_read_less_the_record`, the pin §2
  names for the read set, because it already derives the three sets through the rule. It reads the table through
  `ast`, refuses a table written as a build, holds the row shape, holds every row against itself, and holds each count
  against the set it derives, so a fixture that joins or leaves the corpus moves the pin and the row in the same
  commit. The pin is not renamed, because holding the size of a set is holding that set, and no pin is added.
- What each prose statement became: the two pins that stated the size in their own wording state no number and name
  the pin that holds it, and keep their own measurements. Every document that stated the size names the pin and states
  no number. Check 5 reads a document for a test count and no fixture count, so this half is a document review and
  not a pin, which is what `docs/WRITING_RULES.md` rule 4 allows.
- The citation half of the §23 row: the entry cited `docs/ARCHITECTURE.md` §5.1, §5 has no subsections, and the
  statement the entry named sits in §4.9, so the citation now reads §4.9. `docs/WATCHED_RULES.md` §2 gained the row
  for the pinned rule, §23 lost the row, and `backlog.md` keeps no copy of the closed finding.
- The entry "The pattern measurement in `tests/conftest.py` names corpus output counts as prose, and no pin reads
  them" is not merged here: it holds `.tf` output counts, not the size of the set. It stays open and no decision was
  taken for it in this piece.
- What changed in `tests/conftest.py`: `CORPUS_ROW_FIELDS`, the three rows stated as data, and the docstring line that
  names the table. `tests/test_layout.py::test_the_indexes_name_every_document_under_them` gained one name claim, that
  the root index names the table by the name `CORPUS_ROWS`, and `README.md` §Testing names the table in the paragraph
  that describes `tests/conftest.py`. `tools/check_documents.py` check 4 gained the table name for §1.1.
- What the measurement showed before the piece, read through `tests/conftest.py::input_refusal` over the committed
  corpus: 72 `.xml` files, 69 accepted, 68 read, 3 refused, so the three rows agreed with the sets the rule answered
  before a pin read a row. The 4,692 ordered pair reads in the two pair-read facts are 69 x 68, which is the same size
  read a second way.
- Gate, measured 2026-11-29 single-threaded in one process with no parallel plugin, on the tree that holds this work:
  `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 115 files,
  `python3 tools/check_documents.py` reports no finding, and `python3 -m pytest -p no:cacheprovider` exits 0 with
  1,905 passed and the same 4 `tflint` skips, so 1,909 pins in 55 test modules, in 318.88 s. No count moved against
  the 2026-11-29 measurement of the scan exceptions piece, because one pin body changed and no pin was added or
  renamed. Run times on this machine move between runs, so each figure here is one measurement. No committed golden
  byte moved: `tests/golden` holds no data file, only 87 `.tf` files, and the digest of the committed set equals the
  digest of the working set, so the table changes no printed byte and no report byte.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `docs/README.md`, `docs/WRITING_RULES.md`, `docs/ARCHITECTURE.md` §1.1 and §4.9,
  `docs/WATCHED_RULES.md` §2, §21 and §23, `docs/INPUT_SHAPES.md` §3 rule 4,
  `docs/TEMPLATE_STACK_DEPLOYMENT.md`, `README.md` §Testing, `tools/check_documents.py`, `tests/conftest.py`,
  `tests/test_layout.py`, `tests/test_build_kitchen_sink.py`, `tests/test_api_requests.py`, and
  `tests/test_policy_order.py`.

## Previous position (main, the scan exceptions as one table, 2026-11-29)

The process-debt item "the five scans read five lists of exceptions" is closed, so this piece's detail lives in the
git history and `to-do.md` keeps only the items that still need a decision.

- The decision, recorded at its owner `docs/ARCHITECTURE.md` §1.1: the exceptions are data in one table,
  `tests/conftest.py` (`SCAN_ROWS`), one row per scan with the fields the table states, read as data by each scan pin
  through `tests/conftest.py::scan_row`, and §1.1 names that table as the owner of the exceptions instead of stating
  one scan's exclusion in prose. The table sits in `tests/conftest.py` because it is a test-set fact read by pins in
  five test modules, and no test module imports another test module. A pin cannot read document wording
  (`docs/WRITING_RULES.md` rule 4), so the document half of the tie is the naming of the table, read by check 4, and
  the code half is each pin holding its row against the modules the scan reads.
- The table holds the exception facts and no word list: a word list is what a pin measures, and the pins that measure
  one module's text hold no exception, so a table of words would be read by pins whose lists are not the scan's. A row
  names the scan, the pin that reads it, the set the scan reads, the module the scan exempts, and the name that module
  holds as the rule the scan forbids, so an exemption is ownership and not convenience.
- What the measurement showed, read through `ast` over the test set and the `src/` set before the piece: five pins
  held five lists, the scan words reached 132 pins in 20 test modules, and each exempt module held the name the row
  states, so the table agreed with the code before any pin read a row.
- What changed in `tests/conftest.py`: `SCAN_ROW_FIELDS`, `SRC_SET`, the five rows stated as data, `scan_row`, and
  `src_module`, the one place a row name becomes a module.
- What changed in the five scan pins: each reads its own row and holds no module name of its own, and each holds the
  name the row states against the module the row names. What each already held is kept.
- Two pins added, in the test module `docs/WATCHED_RULES.md` §21 names as the owner of the scan rule:
  `tests/test_reference_edges.py::test_the_scan_table_is_data_with_one_row_shape` and
  `tests/test_reference_edges.py::test_no_scan_pin_holds_an_exception_of_its_own`. No pin was renamed.
- `tests/test_layout.py::test_the_indexes_name_every_document_under_them` gained one name claim, that the root index
  names the table by the name `SCAN_ROWS`, and `README.md` §Testing names the table in the paragraph that describes
  `tests/conftest.py`. `tools/check_documents.py` check 4 gained the table name for §1.1.
- Documents: `docs/ARCHITECTURE.md` §1.1 names the table and holds no row; `docs/WATCHED_RULES.md` §21 names the table
  where the writer scan row named `backlog.md` and the open finding, and the §23 entry closes; `backlog.md` keeps no
  copy of the closed finding and its open list in the entry that names the §23 set loses this item.
- Gate, measured 2026-11-29 single-threaded in one process with no parallel plugin, on the tree that holds this work:
  `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 115 files,
  `python3 tools/check_documents.py` reports no finding, and `python3 -m pytest -p no:cacheprovider` exits 0 with
  1,905 passed and the same 4 `tflint` skips, so 1,909 pins in 55 test modules, in 285.61 s. The count moves by two,
  the two pins this piece adds. Run times on this machine move between runs, so each figure here is one measurement.