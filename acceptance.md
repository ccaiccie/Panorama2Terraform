# Acceptance criteria

This file carries the record for the current task. Completed piece records live in the git history. The epic
records stay as pointers: Epic 13's rules are in `docs/INPUT_SHAPES.md`, and Epic 14's criteria are not restated
here because that epic still has open pieces in `to-do.md` and its decisions are in `docs/IMPORT_BINDING.md` §2.

## Piece, the size of the printed fixture set as one table
(the current task, main, 2026-11-29; the `backlog.md` entry "The printed fixture set is stated as prose, so no pin
holds its size", `docs/WATCHED_RULES.md` §2 row 6 and §23 row 1)

### The decision

Recorded at its owner `tests/conftest.py` (`corpus_fixtures`, the test-set fact `docs/WATCHED_RULES.md` §2 names):
the size of the printed fixture set is data in one table, `tests/conftest.py` (`CORPUS_ROWS`), one row per fact with
the fields the table states, read as data by the pin that holds it, following the pattern of
`tests/conftest.py::SCAN_ROWS` and `src/container_coverage.py` (`PRINTING_KINDS`). The size becomes data a pin
holds, rather than stopping being stated anywhere: a pin that derives the set through the read rule cannot hold a
number it only computes, so the number needs a stated value to be held against, and the project states such a value
as data with one owner (the scan exception table, the printing-kind table, and `SHAPE_PAIR` in
`tests/test_build_kitchen_sink.py`, which already holds a measured answer as data).

The table is in `tests/conftest.py` because it is a test-set fact: no `src/` module owns the fixture set, and the
read rule the set follows is `tests/conftest.py::input_refusal`. `docs/ARCHITECTURE.md` §1.1 names the table as the
owner of the size, states the fields a row holds and no row, and keeps the phrase that the root index names the test
set, which check 4 reads. `README.md` §Testing names the table in the paragraph that describes
`tests/conftest.py`, which is the half `tests/test_layout.py::test_the_indexes_name_every_document_under_them`
reads as a name.

The second half of the decision, on the places that state the size:

1. One pin holds the size, `tests/test_build_kitchen_sink.py::test_the_read_set_is_the_set_the_corpus_pins_read_less_the_record`,
   because that pin already derives the three sets through the read rule and is the pin §2 names for the read set. It
   gains the table half: it reads the table through `ast`, refuses a table written as a build, holds the row shape,
   holds every row against itself, and holds each count against the set it derives. The pin is not renamed, because
   holding the size of a set is holding that set. No pin is added, so no pin count moves.
2. Every row names that pin, so the size has one holder. A row states no fixture name: a fixture name is not a rule,
   and a hostile fixture is skipped by the read rule and not by name.
3. A pin that measures content states no size in its own wording, so the two pins that stated the size as docstring
   wording stop stating it and name the pin that holds it:
   `tests/test_api_requests.py::test_the_committed_responses_are_not_corpus_material` keeps its own response-set
   measurement, and `tests/test_policy_order.py::test_the_key_order_is_the_xml_order_across_the_corpus` keeps the
   blocks, fixtures and rows it counts in its own run.
4. A document names the pin that holds a recorded fact and does not restate the number the table holds
   (`docs/WRITING_RULES.md` rules 1, 3, 5 and 8), so `docs/ARCHITECTURE.md` §4.9, the two pair-read facts in
   `backlog.md`, and the corpus bullet in `to-do.md` name the pin and state no size. Check 5 reads a document for a
   test count and no fixture count, so this half is a document review, not a pin.
5. The citation half of the §23 row is recorded at the place the statement sits: the entry cited
   `docs/ARCHITECTURE.md` §5.1, §5 has no subsections, and the statement the entry names is in §4.9, so the citation
   reads §4.9. The corrected citation is recorded in the commit message, because the §23 row closes in this piece and
   the closed entry holds no citation.
6. The pattern measurement entry in `backlog.md` (`RESOURCE_RE`, `RESOURCE_ADDRESS_RE`, and the corpus output counts
   the comment names) is a separate entry about different facts — `.tf` output counts, not the size of the set — and
   is not merged into this piece. It stays open, and its decision is recorded separately in that entry.

### The evidence, read from the code before the piece

The places that state the size, all of them wording:

- `tests/test_build_kitchen_sink.py::test_the_read_set_is_the_set_the_corpus_pins_read_less_the_record`: 69 accepted,
  68 read, 3 skipped;
- `tests/test_api_requests.py::test_the_committed_responses_are_not_corpus_material`: 5 response files, 69 accepted
  corpus files, 3 refused;
- `tests/test_policy_order.py::test_the_key_order_is_the_xml_order_across_the_corpus`: the 69 accepted fixtures;
- `docs/ARCHITECTURE.md` §4.9 rule 11: the 69 accepted fixtures, with 144, 79 and 65 held by the pin that name's the
  `number` reading rule;
- `backlog.md`, the two pair-read facts: 4,692 ordered pair reads over the 69 accepted fixtures, which is 69 x 68, so
  that measurement is the size read a second way and it moves with the size.

The set, measured 2026-11-29 on the tree before the piece, through `tests/conftest.py::input_refusal` over the
committed corpus: 72 `.xml` files, 69 accepted, 3 refused, 68 read (accepted less `kitchen_sink.xml`). `tests/golden`
holds 87 `.tf` files and no data file.

### Criteria

1. The size is one table, `tests/conftest.py` (`CORPUS_ROWS`), stated as data with `CORPUS_ROW_FIELDS`, and the pin
   that holds it reads it through `ast` and refuses a table written as a build, so the table stays one definition.
2. One row per fact, and every row has `CORPUS_ROW_FIELDS` and nothing else: `pin`, `fact`, `count`. `pin` names the
   pin that reads the row, `fact` names the fact the pin measures, and `count` is the number the pin holds against
   the set it derives. No row names a fixture, and no row states a rule.
3. `tests/test_build_kitchen_sink.py::test_the_read_set_is_the_set_the_corpus_pins_read_less_the_record` keeps what
   it already held, in both directions, and gains the counts: the accepted set through the read rule, the refused set
   as the corpus less the accepted set, and the read set as the accepted set less the tool's own record. A fixture
   that joins or leaves the corpus moves this pin, so the row moves in the same commit.
4. No test module states the size as wording. The pins named in the decision name the pin that holds the size and
   keep their own measurements.
5. `docs/ARCHITECTURE.md` §1.1 names the table as the owner of the size and states the fields a row holds and no
   row; check 4 gains the table name for §1.1, following the pattern it already uses for `SCAN_ROWS` and
   `container_coverage.PRINTING_KINDS`. `README.md` §Testing names the table in the paragraph that describes
   `tests/conftest.py`, and names no pin. `tests/test_layout.py::test_the_indexes_name_every_document_under_them`
   gains one name claim, that the root index names the table by the name `CORPUS_ROWS`.
6. `docs/WATCHED_RULES.md` §2 gains the row for the pinned rule in place of the open-finding row; §23 loses the row.
   `backlog.md` keeps no copy of the closed finding, and the open list in the entry that names the §23 set loses this
   item. `to-do.md` closes the item and keeps the one item that still needs a decision.
7. Plain wording (`docs/WRITING_RULES.md` rule 6), no test count in a document (rule 2, check 5), no restated table
   row (rule 1, check 7), every test-name claim names a name the module defines (rule 3, check 1), no architectural
   or tactile metaphor, no marketing voice, no emoji, and no historical record in the markdown (rule 7).
8. No pin is added and no pin is renamed, so the pin count and the test module count do not move. `agent-status.md`
   records the decision, what changed, and one gate measurement. No committed golden byte moves: `tests/golden` holds
   no data file, only 87 `.tf` files, and a table read by pins changes no printed byte and no report byte; the
   committed set is compared with the working set through `git show`.
9. The root stays clean: the measurements run in `/tmp/opencode` and no measurement file is committed.

### Measurement, 2026-11-29

Run in `/tmp/opencode`, single-threaded, offline, on the tree that holds this work. The gate: `ruff check .`,
`ruff format --check .`, `python3 tools/check_documents.py`, and `python3 -m pytest -p no:cacheprovider`, recorded
as one measurement in `agent-status.md`.

The set measured before the piece, and again on the tree that holds the piece, through `git show` against the working
set: 87 committed `.tf` files and no data file, sha256 over the committed contents `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708`, equal to the digest of the
working set, so no committed golden byte moved and no report byte moved. The table is read by pins, so it changes no
printed byte.

The gate, measured 2026-11-29 single-threaded in one process with no parallel plugin, on the tree that holds this
work: `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 115 files,
`python3 tools/check_documents.py` reports no finding, and `python3 -m pytest -p no:cacheprovider` exits 0 with the
same pin count as the 2026-11-29 measurement of the scan exceptions piece, 1,905 passed and the same 4 `tflint` skips,
so 1,909 pins in 55 test modules, because no pin was added and no pin was renamed. Run time, one measurement: 318.88 s.

The pin that reads the table is one pin reading three rows; the row counts agreed with the set the rule answered
before any document was changed: 72 `.xml` files, 69 accepted, 68 read, 3 refused.
