# To Do

The tracking markdown for the completed pieces is removed here; the git history and the owner
documents hold it. The items that need a fact a live target states are in `backlog.md`. Epic 11 is complete as of
2026-11-23 and Epic 13 as of 2026-11-25, so their piece lists are in the git history and their open facts are in
`backlog.md`. The acceptance criteria for the current piece are in `acceptance.md`, with pointers to the Epic 13
design record and the Epic 14 record.

## Epic 14 — the blocks a run binds to the live config (design record `docs/IMPORT_BINDING.md`)

Planned in the `import-pairing` worktree, 2026-11-23, and merged into main at `9fe33c7`, so the pieces run on
main. The decisions are in `docs/IMPORT_BINDING.md` §2, the criteria are in `acceptance.md`, and the live facts
are in `backlog.md`. No `src/` file is touched until a piece lands, and the shared tracking markdown is joined by
hand against main when a branch still holds work. No piece can be written from an untaken decision, so each piece
names the decision it needs.

### Phase 14A, the mode as data — complete on main, 2026-11-26

The four pieces are complete and committed, so their records live in the git history and the measurements are in
`agent-status.md`. Decision 1 is taken: the two values, and the level the mode sits at. Decision 2 is taken: the field,
the owner that states it, and the answer for a unit the run did not mark. Decision 3 is taken, 2026-11-26: the
declaration names units through `scope=mode` pairs sorted by place, the argument is `--import-mode` held by the CLI, a
declaration that disagrees with a record row is refused before the first write, and `--import-blocks` is removed.
Decision 4 is taken, 2026-11-26: the name is `whole_block`, the owner is the property scan through
`entry_coverage.py`, the severity is WARN, and the fact prints in the report only, so the report gains one section that
names the units a run marked and the entries inside them the scan reads as zero change, grouped by the F3.9 rule, and
prints nothing for a run that marked no unit. The pair and the level are data in `src/import_blocks.py`, the field and
the declaration rule are data and rules in `src/unit_manifest.py`, the pair between a place and the fact it names is
rule 4 of `src/container_coverage.py`, the fact name and the pair answer are rule 4 of `src/entry_coverage.py`, and the
pins that read them as data are in `tests/test_import_blocks.py` group 8 and group 9, `tests/test_unit_manifest.py`
group 10, `tests/test_container_coverage.py` group 5, `tests/test_data_file_gate.py`, `tests/test_codebase_state.py`,
`tests/test_property_coverage.py` and `tests/test_reports.py`, with the pair and the declaration shape read through
`tests/conftest.py`. No committed golden byte moved, because `tests/golden` holds no data file.

### Phase 14B, the facts an id needs

- **14B.1** — the device serial fact for a bound unit, complete on main, 2026-11-27, and committed, so this piece's
  record lives in the git history. Decision 6 was taken 2026-11-26, so the piece read the state document as the
  source, and the live-target half stays in `backlog.md`.
- **14B.2** — the rule types: the shape decision in §2 decision 7, then the instance half of
  `import_blocks.IMPORT_ROW_FIELDS` if the shape changes. Blocked on the F3.5 rulebase value and on a source
  that states the position a live rulebase holds, so it stays out of the pieces until both land.
- **14B.3** — the read-through order for a bound unit, which needs decision 8 and the built-in name table.

### Phase 14C, the plan side and permanence

- **14C.2** — the completeness half for a bound unit, complete on main, 2026-11-28, and committed, so this piece's
  record lives in the git history. Decision 5 was taken 2026-11-28: the half is the round-trip cross-check read at the
  `import` kind for the units the record marks, and not a second rule.
- **14C.3** — permanence: `imports.tf` as permanent codebase content or a first-run file, decided on the
  Terraform measurement in fact 10.

## Process debt, the rules with no owner document (the `backlog.md` entry "Permanent rules have no owner document")

Closed 2026-11-27, so the piece records are in the git history. Each rule set has an owner document named by
`docs/README.md`: `docs/WRITING_RULES.md` for the writing rules, `docs/GATE_AND_CI.md` for the gate and CI rules, and
`docs/WATCHED_RULES.md` for the shape-table rules and the write-path rules. The pin a documents-only piece can move is
`tests/test_layout.py::test_the_indexes_name_every_document_under_them`, the pin that holds the index rule, and it reads
each document through the index that owns the directory the document sits in. No pin body changed.

The first item closed 2026-11-28, so its record is in the git history. The decision: the tie is data, one table
(`src/container_coverage.py`, rule 5, `PRINTING_KINDS`), one row per kind that prints with the module that prints it,
because a pin cannot read document wording (`docs/WRITING_RULES.md` rule 4). `docs/ARCHITECTURE.md` §3.2 names that
table as the owner of the pairing and holds no list of the kinds, and the pin that holds the shape reads the table as
data and holds it against the call sites in both directions, so no name list is left in the pin body. The measurement
that decided the row count is in the commit record: five kinds across four modules, `entry_coverage.py` printing two of
them, and one kind printed by the module that owns the shape, which the pin's earlier text scan could not see because
the owner calls its own function without the module prefix.

What stays open is the rule wording no owner states, and each item needs a decision before a piece can be written:

- the five scans that read five lists of exceptions instead of one table of exceptions, and the writer scan's exclusion
  set, which has no owner statement outside the pin;
- the printed fixture set, stated as prose, so no pin holds its size;
- the names the three test modules hold for their own facts, which the closed five-pins piece left open.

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

- `docs/ARCHITECTURE.md` §1.1 is the owner document for the layout. `AGENTS.md` names the tracking
  markdown set, and each index names every document under it, so a file outside an index is a
  finding.
- Import rule: `docs/ARCHITECTURE.md` §1.1 is its owner. `src/` is one flat namespace, so a module
  may import any `src/` module without a cycle, and nothing under `tests/` may import another test
  module: a fact more than one test module reads is stated once in `tests/conftest.py` and read
  from there. The one test that checks the rule reads only `src/`. A test may import `src` modules
  and `tests/conftest.py` through `importlib`. `src/` may not import from `tests/`. `tools/` is not
  on the test path, so `tests/test_build_kitchen_sink.py` reads the fixture assembler through
  `importlib` on the path `tests/conftest.py` builds once.
- Path 2 adds two modules, `api_requests.py` and `api_to_terraform.py`, and both must be named in
  the `docs/ARCHITECTURE.md` §1 table. `rule_data.py` is a tool module named in the same table, and the
  iterated block and the rule data files add no second naming rule, no second writer, no second console
  line, and no environment name, so the pins that scan the `src/` set read it with the other modules.
  `codebase_state.py` is a data module named in the same table, so the same pins read it: it holds no
  writer, names no file, and states no key or shape rule of its own.
- The corpus is the directory the scan runs over. A hostile fixture in it changes the set the scan
  reports for the other fixtures, so pins that state the printed set name the fixture count. The
  fixture assembler reads the same set by rule: a fixture the F3.8 input rule refuses is skipped,
  and the record is not an input (`tests/test_build_kitchen_sink.py`). A committed API response is
  not corpus material, so it sits in its own set (`tests/responses/`), and the pins that state the
  printed fixture set are not changed by it (`docs/ARCHITECTURE.md` §1.1).
