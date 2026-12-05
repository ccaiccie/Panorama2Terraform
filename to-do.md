# To Do

The tracking markdown for the completed pieces is removed here; the git history and the owner
documents hold it. The items that need a fact a live target states are in `backlog.md`. Epic 11 is complete as of
2026-11-23, Epic 13 as of 2026-11-25, Epic 15 as of 2026-12-01, Epic 16 as of 2026-12-02, and Epic 17 as of
2026-12-03, so their piece lists are in the git history and their open facts are in `backlog.md`. The acceptance
criteria for the current epic are in `acceptance.md`.

## Current feature, Epic 18, the log forwarding profile container emitted

Taken 2026-12-03. The container is the one report-only area whose provider type declares the whole body, so the
F2.9 reason for the report row — the body is not parsed, and a partial profile would be a misconfigured object —
can be closed by reading the body. A rule with a body reaches the codebase, and a policy rule can reference the
profile by name, so this is a product piece and not a document piece.

The pieces are written one at a time, each with its own commit, and each piece names the decision it needs. 18A
recorded the decisions at their owner; 18B read them and put the table, the read and the print in `src/`; 18C writes
the rule that reads the printed blocks against the table.

- **18A** — complete 2026-12-04, so its record is in the git history: the measurements and the decisions it named are
  recorded at their owners, `docs/ARCHITECTURE.md` §4.13 for this table's rules, `docs/WATCHED_RULES.md` §13 as the
  index that links to it, `acceptance.md` for the criteria, `PLAN.md` for the epic record, and `agent-status.md` for
  the measurements. No `src/` file and no `tests/` file changed, so no golden byte moved, and `backlog.md` gained no
  row because the open finding the piece read is answered by the measurement.
- **18B** — complete 2026-12-04, so its record is in the git history: the table as data, the parse reading the
  container through it, the print, the fixture extended in place, the golden the print writes, the pins, and the index
  and document entries that name them. `backlog.md` gained no row, and `CHECK_ORDER` gained no position, because the
  gate rule is 18C.
- **18C** — complete 2026-12-04, so its record is in the git history: the gate rule `log_forwarding_blocks`, read
  after `profile_blocks` in `CHECK_ORDER`, the pins in `tests/test_log_forwarding_blocks.py` (one per finding it can
  report, plus the pins that hold the two findings this table cannot reach, the two readers, the type lookup, the
  entry name, and the position), the `docs/ARCHITECTURE.md` §4.6 entry and the `docs/WATCHED_RULES.md` §13 index
  entry that links to it, and the claims about four shape tables that the fifth one contradicts. Reviewed and merged
  2026-12-04: `log-forwarding-gate` fast-forwards into main at `876c15c`, and the review corrections land at
  `6ddcc65`, where `PLAN.md` and `docs/ARCHITECTURE.md` §4.13 stop calling the container report-only, the §13 index
  row that claims the empty `sensitive` names the pin that reads it, and the `src/resource_mapping.py` comment names
  the rule that reads the table's rows. Two items the review found and did not change are recorded in `backlog.md`:
  the work-id pass over the comment lines no piece wrote, and the two gate-check tables that hold no row for
  `profile_blocks` or `log_forwarding_blocks`.
- **18D** — the full gate measurement and the tracking markdown, with the index names that are still open.

## Decisions that need a choice rather than a measurement, and stay open

The error-code data table, which no piece read and which `backlog.md` keeps open, so a code value inside a
committed response file stays one instance read from that file. The four decisions that need a choice rather than a
measurement: the `value` key printed under four names, the `description` key `parse_tags` does not fill, the order
a merged site record needs, and whether a merged ownership set holds one row per entry identity or one per entry
identity per source. Each of them needs a decision before a piece can be written, and the two pieces that need a
decision are 14B.2, blocked on the F3.5 rulebase value and on a source that states the position a live rulebase
holds, and 14D, the virtual-wire choice.

## Epic 14 — the blocks a run binds to the live config (design record `docs/IMPORT_BINDING.md`)

Planned in the `import-pairing` worktree, 2026-11-23, and merged into main at `9fe33c7`, so the pieces run on
main. The decisions are in `docs/IMPORT_BINDING.md` §2, the criteria are in `acceptance.md`, and the live facts
are in `backlog.md`. No `src/` file is touched until a piece lands, and the shared tracking markdown is joined by
hand against main when a branch still holds work. No piece can be written from an untaken decision, so each piece
names the decision it needs.

- **14B.2** — the rule types: the shape decision in §2 decision 7, then the instance half of
  `import_blocks.IMPORT_ROW_FIELDS` if the shape changes. Blocked on the F3.5 rulebase value and on a source
  that states the position a live rulebase holds, so it stays out of the pieces until both land.
- **14D, the documents piece the recording pass left open** — whether the run should emit `panos_virtual_wire` for a
  virtual-wire unit. The stale claim that the provider has no virtual-wire resource type is corrected 2026-12-02 at
  the fixture header, the test module docstring, and the two code comments; the choice itself moves the `nested-block`
  container row, the print, and the goldens, so it stays in `backlog.md` and no code changed.

## Process debt, the rules with no owner document (the `backlog.md` entry "Permanent rules have no owner document")

Closed 2026-11-27, so the piece records are in the git history. Each rule set has an owner document named by
`docs/README.md`: `docs/WRITING_RULES.md` for the writing rules, `docs/GATE_AND_CI.md` for the gate and CI rules, and
`docs/WATCHED_RULES.md` for the shape-table rules and the write-path rules. The pin a documents-only piece can move
is `tests/test_layout.py::test_the_indexes_name_every_document_under_them`, the pin that holds the index rule, and it
reads each document through the index that owns the directory the document sits in. No pin body changed.

Four items closed, so their records are in the git history: the console-line pairing tie, the scan exceptions, the
size of the printed fixture set, and the fixture names the three test modules hold for their own facts.

Closed 2026-11-29, so this piece's record lives in the git history, and no rule wording stays open in `backlog.md`.
The last item, the pending shape row that names the piece that will give its rule an owner, is decided: the rule has
an owner, `docs/INPUT_SHAPES.md` §3 rule 3, which states it, so it is an index entry in `docs/WATCHED_RULES.md` §1
with the pin that reads the pending half as an absence, and `docs/WATCHED_RULES.md` §23 holds nothing. The pending
vocabulary is not removed, because `pending_on` is a field every row carries and the pins read it as data, so the
piece is documents only: no pin was added, renamed or changed.

## Feature-sized items that stay blocked

Feature-sized items that stay blocked on a fact the tool cannot read offline are recorded in
`backlog.md` and are not pieces here: the rulebase value string and the rule position from a live
target (F3.5), which also gate the rule data column for `rulebase` and the import block for a
rule entry; a config entry inside a stack needs a provider location shape; the EDL
`certificate_profile` field needs a rule that makes the EDL site resolve names; the per-entry
report `profile_name` column needs a value the provider does not declare; the path 2 live facts in
`docs/API_CONVERSION_PATH.md` §4 need a live target; and the two shapes the F5.6 comparison table cannot
state as one name need a fixture that exercises them, because the table's content is read from a
measurement over the committed corpus rather than from a name; the tag half also needs the parse to fill the
`description` key its row declares, which `parse_tags` does not read.

## Rules the layout keeps

- `docs/ARCHITECTURE.md` §1.1 is the owner document for the layout. `DRAFT.md` names the tracking markdown set, and
  each index names every document under it, so a file outside an index is a finding. `REVIEW.md` owns the rule that
  drafting happens in a worktree and is reviewed before merging back.
- The instruction markdown, complete 2026-12-04, so its record is in the git history: `AGENTS.md` is removed from the
  tree, the instruction set is `DRAFT.md` for a drafting agent and `REVIEW.md` for a reviewing agent, the root index
  names both, and the documents, the two pin docstrings and the two sets in `tools/check_documents.py` that named
  `AGENTS.md` name the file that owns each rule. Reviewed and merged 2026-12-04: `agents-instruction` fast-forwards
  into main at `b016b8d`, and the review corrections land at `dd820cd`, where the three historical-record claims name
  `docs/WRITING_RULES.md` rule 7 and the `tools/` test-path row names only `docs/ARCHITECTURE.md` §1.1.
- Import rule: `docs/ARCHITECTURE.md` §1.1 is its owner. `src/` is one flat namespace, so a module
  may import any `src/` module without a cycle, and nothing under `tests/` may import another test
  module: a fact more than one test module reads is stated once in `tests/conftest.py` and read
  from there. The one test that checks the rule reads only `src/`. A test may import `src` modules
  and `tests/conftest.py` through `importlib`. `src/` may not import from `tests/`. `tools/` is not
  on the test path, so `tests/test_build_kitchen_sink.py` reads the fixture assembler through
  `importlib` on the path `tests/conftest.py` builds once.
- Path 2 adds two modules, `api_requests.py` and `api_to_terraform.py`, and both must be named in
  the `docs/ARCHITECTURE.md` §1 table. `rule_data.py` is a tool module named in the same table, and the
  iterated block and the rule data files add no second naming rule, no second console line, and no environment name,
  so the pins that scan the `src/` set read it with the other modules.
  `codebase_state.py` is a data module named in the same table, so the same pins read it: it holds no
  writer, names no file, and states no key or shape rule of its own.
- The corpus is the directory the scan runs over. A hostile fixture in it changes the set the scan reports for the
  other fixtures, so the size of the printed set is data in one table, `tests/conftest.py` (`CORPUS_ROWS`), read as
  data by the pin that holds it, and no pin or document states the number. The fixture assembler reads the same set
  by rule: a fixture the F3.8 input rule refuses is skipped, and the record is not an input
  (`tests/test_build_kitchen_sink.py`). A committed API response is not corpus material, so it sits in its own set
  (`tests/responses/`), and the pins that read the printed fixture set are not changed by it
  (`docs/ARCHITECTURE.md` §1.1).
