# Acceptance criteria

This file carries the record for the current task. Completed piece records live in the git history. The epic
records stay as pointers: Epic 13's rules are in `docs/INPUT_SHAPES.md`, and Epic 14's criteria are not restated
here because that epic still has open pieces in `to-do.md` and its decisions are in `docs/IMPORT_BINDING.md` §2.

## Piece, the scan exceptions as one table
(the current task, main, 2026-11-29; the `backlog.md` entry "Permanent rules have no owner document", §23 row 1)

The decision, recorded at its owner `docs/ARCHITECTURE.md` §1.1: the exceptions are data in one table,
`tests/conftest.py` (`SCAN_ROWS`), one row per scan with the fields the table states, read as data by each scan pin
instead of a list the pin holds, and §1.1 names that table as the owner of the exceptions instead of stating the
writer scan's exclusion in prose. The table sits in `tests/conftest.py` because it is a test-set fact read by pins in
five test modules, and no test module may import another test module (`docs/ARCHITECTURE.md` §1.1), so the shared
row reader is `tests/conftest.py::scan_row`. A pin cannot read document wording (`docs/WRITING_RULES.md` rule 4), so
the document half of the tie is the naming of the table, read by check 4, and the code half is each pin holding its
row against the modules the scan reads.

The table holds the exception facts only, not the words each scan forbids: a word list is what a pin measures, and
132 pins in 20 test modules hold one, most of them inside a longer list of rule names the pin compares against one
module, so a table of words would be read by pins whose lists are not the scan's. The exception fact is the part that
has no owner outside the pin, and it is what a row can state.

### Criteria

1. The exceptions are one table, `tests/conftest.py` (`SCAN_ROWS`), read through `tests/conftest.py::scan_row`, and
   the table is data: a pin reads it through `ast` and refuses a table written as a build, so no test module holds a
   row reader of its own.
2. One row per scan, and every row has `SCAN_ROW_FIELDS` and nothing else: `scan`, `pin`, `set`, `exception`, `fact`.
   `set` is the set the scan reads, either the name of the whole `src/` set or the module names the scan reads as a
   subset; `exception` names the module the scan exempts, the first being the owner of the rule the scan forbids and
   the rest being modules exempt because they hold no wording of that kind; `fact` is the name the owner holds, which
   is the reason the row exempts it.
3. Each of the five scan pins reads its own row through `scan_row` and holds no module name of its own, so the
   exemption comes from the table: `tests/test_write_path.py::test_one_function_writes_bytes_and_no_other_module_writes_a_file`,
   `tests/test_write_path.py::test_no_flag_names_the_write_path`,
   `tests/test_variables.py::test_the_entry_point_names_no_environment_name_of_its_own`,
   `tests/test_container_coverage.py::test_the_console_line_shape_is_stated_in_one_place`, and
   `tests/test_unit_manifest.py::test_the_manifest_defines_no_second_sanitize_or_naming_rule`.
4. Each scan pin keeps what it already measured, and gains the other half of the tie: the exempt module holds the
   name the row states, so an exemption is justified by ownership and not by convenience. A pin that checks one
   module's text for a rule name holds no exemption, so it reads nothing from the table, and the word lists stay with
   the pins.
5. Two pins read the table as data and hold no row of their own, in the test module §21 names as the owner of the
   scan rule, `tests/test_reference_edges.py`:
   `tests/test_reference_edges.py::test_the_scan_table_is_data_with_one_row_shape` and
   `tests/test_reference_edges.py::test_no_scan_pin_holds_an_exception_of_its_own`. The first reads the table through
   `ast`, holds the row shape, and holds each row against the code: every `pin` names a test function that exists in
   the module the row names, every module name in a row is a module under `src/`, and every `fact` is a name the
   module the row names defines. The second reads each scan pin's body through `ast` and holds that the pin calls
   `scan_row` and names no module as a literal, so a new scan pin or a new exemption has to be a row in the same
   commit.
6. `tests/test_layout.py::test_the_indexes_name_every_document_under_them` gains one name claim: the root index names
   the table by the name `SCAN_ROWS`, which is the document half of the tie and is read as a name, not as wording.
   `README.md` §Testing names the table in the paragraph that describes `tests/conftest.py`, and names no pin.
7. `docs/ARCHITECTURE.md` §1.1 names the table as the owner of the scan exceptions, states the fields a row holds and
   no row, and keeps the phrase that the root index names the test set, which check 4 reads. Check 4 gains the table
   name for §1.1, following the pattern it already uses for `container_coverage.PRINTING_KINDS` in §3.2.
8. `docs/WATCHED_RULES.md` §21 names the table where the writer scan row names `backlog.md` and the open finding, and
   §23 loses the row that is closed here. `backlog.md` keeps no copy of the closed finding, and its open list in the
   entry that names the §23 set loses this item. `to-do.md` closes the item and keeps the two items that still need a
   decision.
9. Plain wording (`docs/WRITING_RULES.md` rule 6), no test count in a document (rule 2, check 5), no restated table
   row (rule 1, check 7), every test-name claim names a name the module defines (rule 3, check 1), no architectural or
   tactile metaphor, no marketing voice, no emoji, and no historical record in the markdown (rule 7).
10. The pin count moves by two, the two pins in `tests/test_reference_edges.py`, so `agent-status.md` records the new
    count and the two names. No pin is renamed, so no document claim moves besides the ones this piece writes. No
    committed golden byte moves: `tests/golden` holds no data file, only 87 `.tf` files, and a table read by pins
    changes no printed byte and no report byte.
11. The root stays clean: the measurements run in `/tmp/opencode` and no measurement file is committed.

### Measurement, 2026-11-29

Read through `ast` over the test set and the `src/` set, in process, offline, on the tree before the piece:

- The five pins hold five lists: the writer scan exempts `write_path.py` as a name inside the pin body; the no-flag
  scan holds `LAYOUT_WORDS` and the seven-module set that defines no `add_arguments` (`naming.py`,
  `unit_manifest.py`, `import_blocks.py`, `commit_actions.py`, `site_data.py`, `sanity_checks.py`, `write_path.py`);
  the environment-name scan exempts `source_fetch.py`; the console-line scan holds the report-only set
  (`ownership.py`, `reference_edges.py`, `state_coverage.py`) and exempts `container_coverage.py`; the
  second-naming-rule scan holds the three names `sanitize_name`, `sanitize`, `name_ref` and names no owner.
- Each exemption is the module that owns the rule the scan forbids, read as content: `write_path.py` defines
  `write_file`, `panorama_to_terraform.py` defines `shared_arguments`, `source_fetch.py` holds `API_KEY_ENV`,
  `container_coverage.py` holds `CONSOLE_PREFIX`, `naming.py` defines `sanitize`. So a row can name the exemption and
  the name that justifies it, and the pin can measure both, which is what the table adds.
- The scan words reach 132 pins in 20 test modules, 33 of them inside a list that mixes scan words with other rule
  names, so the table states no word list and no pin's word list becomes a copy of the table.
- `ET.ElementTree(` is held by no `src/` module today, so the writer scan holds an empty set for that word; the word
  stays in the pin, because the pin measures the absence.
- Read through `ast`, the table agrees with the code as it stands: each row names a pin that exists, each module name
  is a module under `src/`, and each `fact` is a name that module defines, so the pins pass on the tree before the
  pins read the rows.

### Gate measurement, 2026-11-29

Run single-threaded, in one process, with no parallel plugin, on the tree that holds this piece:

1. `ruff check .` clean at `py310` with the 120-character line length.
2. `ruff format --check .` clean on 115 files.
3. `python3 tools/check_documents.py` reports no finding.
4. `python3 -m pytest -p no:cacheprovider` exits 0 with 1,905 passed and the same 4 `tflint` skips, so 1,909 pins in
   55 test modules, in 285.61 s. The count moves by two, the two pins this piece adds in
   `tests/test_reference_edges.py`. Run times on this machine move between runs, so each figure here is one measurement.
5. No committed golden byte moved: `tests/golden` holds no data file, only 87 `.tf` files. Measured in
   `/tmp/opencode`, the sha256 of the committed set read through `git show` equals the sha256 of the working set
   (`a4d574af6b41e3c5a518270bc8a70b8049e93d20fbcd879fcce85ce6194523fd`), and no golden file is named in the changed
   file list, so the table changes no printed byte and no report byte. No measurement file is committed. The files
   this piece changed are
   `tests/conftest.py`, `tests/test_write_path.py`, `tests/test_variables.py`, `tests/test_container_coverage.py`,
   `tests/test_unit_manifest.py`, `tests/test_reference_edges.py`, `tests/test_layout.py`, `tools/check_documents.py`,
   `docs/ARCHITECTURE.md`, `docs/WATCHED_RULES.md`, `README.md`, `to-do.md`, `backlog.md`, `agent-status.md`,
   `acceptance.md`.
