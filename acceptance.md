# Acceptance criteria

This file carries the record for the current task. Completed piece records live in the git history. The epic
records stay as pointers: Epic 13's rules are in `docs/INPUT_SHAPES.md`, and Epic 14's criteria are not restated
here because that epic still has open pieces in `to-do.md` and its decisions are in `docs/IMPORT_BINDING.md` §2.

## Piece, the fixture name each test module states for its own fact
(the current task, main, 2026-11-29; the `backlog.md` entry "The pair's two names are still stated inside the three
modules, for facts of their own", read at `docs/MULTI_RUN_CODEBASE.md` §5 rule 1)

### The decision

Two facts sit on the same two files, and the measurement separates them:

1. **The pair, as a pair.** The committed pair is the pattern the partial-run pins read: one run writes a codebase
   and a second run writes into a copy of its output. It is read through `tests/conftest.py` by pins in nine test
   modules, so it is a fact more than one test module reads and its names stay in `tests/conftest.py`
   (`CODEBASE_FIXTURE` and `RUN_FIXTURE`), which is the rule `docs/ARCHITECTURE.md` §1.1 owns.
2. **A single run.** A name that a module uses to run one fixture measures that module's own fact: the run it
   reads, not the pattern. Each of these names is defined in exactly one test module and read only by that module's
   pins, so option 2 of the item does not apply and each name stays in the module that defines it. The rule that a
   fact one test module reads is stated inside that module, which is its owner, is stated once at
   `docs/ARCHITECTURE.md` §1.1, the owner of the import rule.

The decision is recorded at `docs/MULTI_RUN_CODEBASE.md` §5 rule 1, which already names `tests/conftest.py` as
stating the two runs, and links to §1.1 for the rule rather than restating it.

The half that reads the pattern by name is the only place the measurement found a module stating the pattern a
second time, so it is the code change. `tests/test_data_file_gate.py::test_the_data_rule_reads_a_merged_record_through_the_same_reader`
runs the pair with `KITCHEN` and a string literal, and builds the merged rows in the pin body although
`tests/conftest.py::write_merged_records` states that step for the same module. The pin reads the pair through
`tests/conftest.py` (`CODEBASE_FIXTURE`, `RUN_FIXTURE`, `partial_run`) and the merged record through
`write_merged_records`, and keeps its own measurement: each row reads back as itself through `parse_rows`, no
finding, and the count that names the four root records. `KITCHEN` stays, because the pin that measures a single
kitchen run is the fact that name names.

What holds a name, without reading document wording (`docs/WRITING_RULES.md` rule 4):

- the pin that runs the name measures the fact the name names, so a change to the name moves that pin's measurement
  in the same commit;
- `tools/check_documents.py` check 1, which reads each claim in the shape `tests/<module>.py::<name>` and answers
  whether the module defines that name, so the names written as claims at the owner are held as names and not as
  wording. Check 4 gains no phrase, so no sentence in §1.1 becomes unparaphrasable, which is the debt the
  "Checks read an exact phrase" entry records;
- `tests/test_layout.py::test_the_indexes_name_every_document_under_them` is unchanged, because no new document or
  name enters an index.

A fixture name is not a rule, so no table states one: the shape table rule
`tests/test_input_shapes.py::test_no_row_names_a_file_name_or_a_fixture` already refuses a row that names a fixture,
so these names cannot become table rows, and no pin reads a test module for a fixture name, so no pin is added.

### The evidence, read from the code before the piece

Measured 2026-11-29 through `ast` over the test set on the tree at `e368ecc`:

- the pair, as the pair, is read through `tests/conftest.py` by 46 pins in 9 test modules: `test_codebase_state.py`
  (11), `test_data_file_gate.py` (1), `test_provenance.py` (1), `test_reports.py` (4), `test_round_trip.py` (2),
  `test_sanity_gate.py` (3), `test_state_coverage.py` (16), `test_state_input.py` (5), `test_unit_manifest.py` (4);
- each single-run name is defined in one module and read only inside it: `KITCHEN` in
  `tests/test_data_file_gate.py` (3 pins, 2 of them single runs), `KIND_FIXTURE` and `PROPERTY_SCAN_FIXTURE` in
  `tests/test_round_trip.py` (5 pins and 2 pins, all single runs); `tests/test_sanity_gate.py` defines no fixture
  name and names three files inside one pin, with the unit counts that pin measures (11, 2, 1), which are its own
  measurement;
- the pattern pins read the pair through `partial_run` (1 in `test_data_file_gate.py`, 1 in `test_round_trip.py`, 3
  in `test_sanity_gate.py`), and `tests/test_round_trip.py::test_the_import_count_is_read_inside_the_run_s_unit_set`
  reads the pair's names through `tests/conftest.py` while building its own copy, because it needs the declaration
  built from the first run's rows before the second run;
- the 2026-11-25 measurement still holds after `SCAN_ROWS` (`d072358`) and `CORPUS_ROWS` (`e368ecc`): no fixture
  name moved into either table, and no pin in the three modules reads a table;
- pins per module: `tests/test_data_file_gate.py` 30, `tests/test_round_trip.py` 41, `tests/test_sanity_gate.py`
  52, and the test set holds 1,233 test functions in 55 modules, so 1,909 pins with parametrization and the same 4
  `tflint` skips on this machine, where `tflint` is absent;
- no pin reads a test module for a fixture name. The pins that read test modules read them for the shape table's
  rows and members, for the scan exception table, and for one call pattern; none reads a module for a fixture name,
  which is why nothing held the three names before this piece;
- `tests/golden` holds 87 `.tf` files and no data file.

### Criteria

1. A fixture name that a single test module measures stays in that module, and `tests/conftest.py` states a name
   only for a fact more than one test module reads. `KITCHEN`, `KIND_FIXTURE` and `PROPERTY_SCAN_FIXTURE` are not
   moved, and no name is added to `tests/conftest.py`.
2. `tests/test_data_file_gate.py::test_the_data_rule_reads_a_merged_record_through_the_same_reader` reads the pair
   through `tests/conftest.py` and the merged record through `write_merged_records`, so no test module states the
   pattern by name or builds a merged row by hand, and keeps its own measurement: the read-back through
   `parse_rows`, the no-finding answer, and the count 8.
3. `tests/test_data_file_gate.py` no longer imports `codebase_state`, because the pin that read the join key
   through it now reads the merge through `tests/conftest.py`, so the comment in `tests/conftest.py` that names the
   test modules reading `codebase_state.JOIN_KEYS` names one module.
4. The three names that stay with their modules are recorded as claims the owner names, in the shape check 1 reads:
   `tests/test_data_file_gate.py::KITCHEN`, `tests/test_round_trip.py::KIND_FIXTURE`, and
   `tests/test_round_trip.py::PROPERTY_SCAN_FIXTURE`; the three single runs `tests/test_sanity_gate.py` measures are
   recorded through the pin that holds them,
   `tests/test_sanity_gate.py::test_for_a_single_run_the_run_set_and_the_record_set_are_the_same_set`. Check 1 reads
   each claim and answers whether the module defines the name.
5. The rule is stated once, at `docs/ARCHITECTURE.md` §1.1, as the other half of the import rule it already owns;
   `docs/MULTI_RUN_CODEBASE.md` §5 rule 1 names the facts it reads through that rule and links to §1.1, so the two
   documents state one rule between them. `docs/WATCHED_RULES.md` gains no row, because the rule now has an owner
   statement, and its §23 table keeps only the pending shape row.
6. No pin is added and no pin is renamed, so the pin count and the test module count do not move, and no document
   claim moves. `tests/test_layout.py::test_the_indexes_name_every_document_under_them` is unchanged.
7. No pin holds a fixture-set count. The unit counts inside
   `tests/test_sanity_gate.py::test_for_a_single_run_the_run_set_and_the_record_set_are_the_same_set` are that pin's
   measurement, so they stay in the pin, and `CORPUS_ROWS` keeps the only fixture-set size.
8. `backlog.md` keeps no copy of the closed finding, `to-do.md` closes the item and keeps the items that still need
   a decision, `README.md` §Testing is unchanged because it names each module once and states no rule, and
   `agent-status.md` records the decision, what changed, and one gate measurement.
9. Plain wording (`docs/WRITING_RULES.md` rule 6), no test count in a document (rule 2, check 5), no restated table
   row (rule 1, check 7), every test-name claim names a name the module defines (rule 3, check 1), no architectural
   or tactile metaphor, no marketing voice, no emoji, and no historical record in the markdown (rule 7).
10. No committed golden byte moves: `tests/golden` holds no data file, only 87 `.tf` files, and the committed set is
    compared with the working set through `git show`. The gate runs single-threaded in one process with no parallel
    plugin, the measurements run in `/tmp/opencode`, no measurement file is committed, and no test reads a network.

### Measurement, 2026-11-29

Run in `/tmp/opencode`, single-threaded, offline, on the tree that holds this work. The gate: `ruff check .`,
`ruff format --check .`, `python3 tools/check_documents.py`, and `python3 -m pytest -p no:cacheprovider`, recorded
as one measurement in `agent-status.md`.

The golden set, read through `git show` against the working set: 87 committed `.tf` files and no data file, sha256
over the committed contents `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708`, equal to the digest
of the working set, and no file name or content differs between the two, so no committed golden byte moved and no
report byte moved. The pin that changed reads the pair and the merge through `tests/conftest.py`, so it measures the
same bytes as before: no finding, the count 8, and each merged row reading back as itself.

The gate, measured 2026-11-29 single-threaded in one process with no parallel plugin, on the tree that holds this
work: `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 115
files, `python3 tools/check_documents.py` reports no finding in 9.73 s, and `python3 -m pytest -p no:cacheprovider`
exits 0 with 1,905 passed and the same 4 `tflint` skips, so 1,909 pins in 55 test modules, in 315.34 s. No count
moved against the 2026-11-29 measurement of the printed fixture set piece, because one pin body changed and no pin
was added or renamed, and the three test modules that hold their own names keep the same pins: 30 in
`tests/test_data_file_gate.py`, 41 in `tests/test_round_trip.py`, and 52 in `tests/test_sanity_gate.py`. The two
ruff reads answered from their cache in under 0.1 s each. Run times on this machine move between runs, so each
figure here is one measurement, and `tflint` is absent on this machine, which is why the 4 skips are the skips.
