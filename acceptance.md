# Acceptance criteria

This file carries the record for the current task. Completed piece records live in the git history. The epic
records stay as pointers: Epic 13's rules are in `docs/INPUT_SHAPES.md`, and Epic 14's criteria are not restated
here because that epic still has open pieces in `to-do.md` and its decisions are in `docs/IMPORT_BINDING.md` §2.

## Piece, the tie between the kinds that print and the modules that print them
(the current task, main, 2026-11-28)

The decision, recorded at its owner `docs/ARCHITECTURE.md` §3.2: the tie is one table in
`src/container_coverage.py`, `PRINTING_KINDS`, one row per kind that prints with the module that prints it, read as
data by the pin that holds the shape, and §3.2 names that table as the owner of the pairing instead of holding a
list of its own. A pin cannot read document wording (`docs/WRITING_RULES.md` rule 4), so the pin holds the table
against the call sites in the code and the document names the table; check 4 reads §3.2 for the table name, which is
a document review and not a pin.

The evidence, read from the code 2026-11-28: the pin named three modules (`entry_coverage.py`,
`shadow_coverage.py`, `split_device_groups.py`) and §3.2 named five kinds, and the two lists do not pair one to one.
`entry_coverage.py` prints two kinds, the gap entry through `console_lines` and the property finding through
`property_console_lines`. The fifth kind, the container coverage finding, is printed by `container_coverage.py`
itself through `console_lines`, so the pin could not name it: its scan read the qualified call text
`container_coverage.console_line(`, and the owner calls its own function without the module prefix. Five kinds, four
modules, five call sites, one call site per kind. So the table needs one row per kind, and the pin reads the call
sites through `ast`, which sees the owner's own call and reads no call from a docstring.

### Criteria

1. The tie is one table, `src/container_coverage.py` (`PRINTING_KINDS`), one row per kind that prints with the
   module that prints it, and the table is data: the pin reads it through `ast` and refuses a table written as a
   build, so the pins read the table as data and hold no copy of a row. The module states the table as its fifth
   rule, and the pin that holds the shape is the pin that reads it.
2. The pin holds the table against the call sites in both directions: every row names a module that calls the shape,
   and every module that calls the shape is named by exactly as many rows as it has call sites, so a module that
   starts calling the shape or a kind that starts printing has to become a row in the same commit, and a row that
   names a module that stopped calling the shape is a finding.
3. The call sites are read through `ast`, so the owner module's own call counts as a call site — the shape's owner
   prints its own kind, so it is a row like the others — and a docstring that names the shape is not a call site.
4. The pin keeps what it already held: one function states the shape, no other module builds the console prefix, the
   three report-only scans (`ownership.py`, `reference_edges.py`, `state_coverage.py`) state no console wording, and
   no printing module defines a second shape. No new console kind appears.
5. `docs/ARCHITECTURE.md` §3.2 names the table as the owner of the pairing and holds no list of the kinds, so the
   document names the owner it reads the tie through (the rule Piece 12A.3 took on 2026-11-23), and check 4 reads
   the section for the table name. The §1 module row for `container_coverage.py` names §3.2 as the section that owns
   the pairing, so the module index names the section once and states no row. The scan sections keep their own facts
   about what each scan prints, so the table is the one list and no scan section holds a list of its own.
6. The exact phrases check 4 reads in §3.2 are not disturbed: the shape string stated once, the name of the function
   that holds it, and the two phrases the check forbids. No input shape table row is restated (rule 1, check 7), and
   `docs/README.md` is unchanged because its machine-table paragraph already names `src/container_coverage.py`.
7. `docs/WATCHED_RULES.md` §5 names the table as the owner of the pairing, its open-finding row is removed, and the
   §23 entry closes. `backlog.md` keeps no copy of the closed finding, and the open list in the entry that names the
   §23 set loses this item. `to-do.md` closes the item and keeps the remaining open items with their own decisions.
8. `README.md` §Testing names each module once and names no pin, so it is unchanged (rule 2, check 6). Every
   test-name claim a document makes names a name the module defines (rule 3, check 1), and every pin a document
   names still exists.
9. Plain wording (`docs/WRITING_RULES.md` rule 6), no test count in a document (rule 2, check 5), no architectural or
   tactile metaphor, no marketing voice, and no emoji.
10. No pin is added and no pin is renamed, so no document claim moves and the pin count does not move; the piece
   changes one pin body. No committed golden byte moves: `tests/golden` holds no data file, only 87 `.tf` files, and
   the table changes no printed byte and no report byte.
11. The root stays clean: the measurements ran in `/tmp/opencode` and no measurement file is committed.

### Measurement, 2026-11-28

Read through `ast` over the `src/` set, in process, offline, on the tree before the piece:

- The text scan the pin ran found three modules: `entry_coverage.py` (2 qualified calls),
  `shadow_coverage.py` (1), `split_device_groups.py` (1). `container_coverage.py` was not in it, because the owner
  calls its own function without the module prefix, and §3.2 names a kind that the owner prints.
- The `ast` read finds five call sites in four modules: `container_coverage.py` 1 (`console_lines`, the container
  coverage finding), `entry_coverage.py` 2 (`console_lines`, the gap entry, and `property_console_lines`, the property
  finding), `shadow_coverage.py` 1 (`console_lines`, the shadow line), `split_device_groups.py` 1
  (`console_lines`, the splitter line). Each call site is inside one block function, so the pairing is one row per
  kind and one call site per kind.
- The table the piece writes holds five rows: the container coverage finding, the gap entry, the property finding,
  the shadow line, and the splitter line. Read as data through `ast`, the table agrees with the call sites in both
  directions, so the pin passes on the tree as it stands. Three shapes were tested offline with the same read: a
  module that calls the shape with no row fails the hold, a row that names a module with no call site fails it, and a
  docstring that only names the shape does not enter the count, so the table stays the statement and the call sites
  stay the measurement.

### Gate measurement, 2026-11-28

Run single-threaded, in one process, with no parallel plugin, on the tree that holds this piece:

1. `ruff check .` clean at `py310` with the 120-character line length.
2. `ruff format --check .` clean on 115 files, the same count as the baseline.
3. `python3 tools/check_documents.py` reports no finding.
4. `python3 -m pytest -p no:cacheprovider` exits 0 with 1,903 passed and the same 4 `tflint` skips, so 1,907 pins in
   55 test modules, in 403.60 s. No count moved against the baseline, because no pin was added and no pin was renamed;
   one pin body changed. Run times on this machine move between runs, so each figure here is one measurement.
5. No committed golden byte moved: `tests/golden` holds no data file, only 87 `.tf` files, and the table changes no
   printed byte and no report byte. The files this piece changed are `src/container_coverage.py`,
   `tests/test_container_coverage.py`, `tools/check_documents.py`, `docs/ARCHITECTURE.md`, `docs/WATCHED_RULES.md`,
   `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`; `README.md` is not among them, because §Testing names
   each module once and names no pin.
