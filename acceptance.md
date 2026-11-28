# Acceptance criteria

This file carries the record for the current task. Completed piece records live in the git history. The epic
records stay as pointers: Epic 13's rules are in `docs/INPUT_SHAPES.md`, and Epic 14's criteria are not restated
here because that epic still has open pieces in `to-do.md` and its decisions are in `docs/IMPORT_BINDING.md` §2.

## Piece, decision 5 is taken and the completeness half is written (`docs/IMPORT_BINDING.md` §2, `src/sanity_checks.py`)
(the current task, main, 2026-11-28)

Decision 5, recorded at its owner: the completeness half for a bound unit — one block per entry the run's ledger
reads as `emitted` — is the same rule as the round-trip cross-check, read at the `import` kind for the units the
record marks, and not a second rule. The evidence is that every part of the half is already owned elsewhere: the
block reader, the ledger, the scope rule, the join table, the unit rule, the marked set, the destination and the
severity each have one owner, so a second rule would state its own join, scope, unit set and destination. The piece
records the decision at the owner, writes the rule so the code reads the marked set through the row owner and names
the kind the count read, and pins it.

### Criteria

1. The decision is stated once, at `docs/IMPORT_BINDING.md` §2, as taken on 2026-11-28, and the document names the
   pins that hold it. `docs/README.md` is unchanged because the table already names that document. The §2 opening
   line and facts 1 and 5 point at the decision as taken instead of as needed.
2. `src/sanity_checks.py::check_round_trip` reads the block set at two kinds: the `resource` kind for every unit the
   run read rows for, and the `import` kind only for a unit the record marks with the value that writes blocks. The
   marked set is read through `unit_manifest.parse_rows`, `unit_manifest.marked_units` and
   `unit_manifest.unit_writes_blocks`, so the rule states no unit rule, no row field, no value of the pair, no second
   mode rule, no second shape rule, no second name list, no second destination rule and no second block reader of its
   own. The block side is read inside the run's unit set, which `docs/MULTI_RUN_CODEBASE.md` §5 rule 3 already states.
3. The fact names the kind the count read, because one unit and one row can be counted at two kinds. For the blocks
   a run wrote the import count is the same number as the resource count, because `record_import_row` is called at
   the block print site, so a fact that named no kind would state the same fact twice.
4. The no-block position names the file the kind's owner states: `output_file` read from the matrix row for the
   `resource` kind, and `import_blocks.IMPORT_FILE` for the `import` kind, so `position` takes the name as an
   argument and the rule states no file name of its own.
5. The severity stays WARN, following `docs/ARCHITECTURE.md` §4.6 rule 1 and `entry_coverage.PROPERTY_RULE`, so the
   exit code stays with the rules that read the files, and a run that declares no pair and a run that declares the
   pairs its own rows name exit the same on the same input.
6. The four `*_policy_rules` rows keep `rule_data.parse_rows` as their block side and enter no `import` count,
   because `import_blocks.render` writes no block for a row that states the rule decision; `check_import_blocks`
   reads an `import` block for a rule type as its own finding. Decision 7 stays untaken, so this piece holds the count
   half and not the shape.
7. Everything the rule reads can be read offline, so no pin calls a network and a run with no network passes. The
   populations the decision cannot settle offline stay in `backlog.md`: the three categories `tests/test_round_trip.py`
   names, the read-through names, and the entries outside the scan scope.
8. The pins for the decision are one per criterion, in `tests/test_round_trip.py`, and each pins a fact read through
   its owner rather than restating a rule: 1.9, 2.9, 2.10, 3.11, 3.12 and 5.2 are new, and 2.2 and 3.8 state the kind
   the fact read. The pins that read plain runs do not move, because a plain run declares no pair and so marks no
   unit: `tests/test_sanity_gate.py`, `tests/test_api_path.py`, `tests/test_data_file_gate.py`, and the corpus pins
   4.3 and 4.4.
9. `docs/ARCHITECTURE.md` §4.6 states the two kinds the count reads and names the pins for the decision, and the §4.6
   check table row states the fact per unit, row and kind. `docs/WATCHED_RULES.md` §16 names the two kinds and the
   pins that hold them. `README.md` §Testing names the module once, so its entry for `tests/test_round_trip.py` is
   extended and no second entry appears.
10. Plain wording (`docs/WRITING_RULES.md` rule 6), no test count in a document (rule 2, check 5), no restated input
    shape table row (rule 1, check 7), no architectural or tactile metaphor, no marketing voice, and no emoji. The
    exact phrases checks 4 and 6 read in `docs/ARCHITECTURE.md` and `README.md` are not disturbed.
11. Every test-name claim names a name the module defines (rule 3, check 1), and every pin number a module docstring
    claims names a pin the module holds. The pin that holds criterion 1.8 is named by its function name, because no
    pin carries the number 1.8.
12. No committed golden byte moves: `tests/golden` holds no data file, only 87 `.tf` files, so a fact that names the
    kind changes no golden byte. No data file in the corpus changes, because the rule reads the records and writes none.
13. The root stays clean: the measurements ran in `/tmp/opencode` and no measurement file is committed.

### Measurement, 2026-11-28

Read through `tests/conftest.py`, in process, offline:

- `interfaces_other.xml`, a run that declares no pair: 2 record rows, the marked set empty, 2 findings, both at the
  `resource` kind, which are the pins 2.2 and 4.3 read today.
- The same fixture with the pairs its own rows name: 2 pairs, 2 marked units (`shared_a6577c11` and
  `vsys1_b3e94a35`), the reader reads 6 `import` blocks and 6 `resource` blocks, and the rule reports 4 facts, 2 at
  each kind; for each of the 2 rows the two counts are the same pair, so a fact that named no kind would state the
  same fact twice (pin 2.9).
- The declared run with no block read: 8 findings, all at line 0, 4 naming `vsys1_b3e94a35/imports.tf` and 4 naming
  `vsys1_b3e94a35/interfaces.tf` (pin 2.10).
- One planted file with one block of each of the four kinds in the gap unit: the reader reads 9 blocks at the four
  kinds and 6 at the `resource` kind; the plain run reports 2 findings and the declared run reports 5, 3 at the
  `import` kind and 2 at the `resource` kind, so the planted `import` block enters the count only for the run that
  marks the unit (pin 3.8).
- `security_rules.xml` with the pairs its own rows name: the marked set is `production_dg_6ce3cc69` and
  `shared_a6577c11`, the cross-check reports nothing, and a planted rule-type `import` block inside a marked unit
  still reports nothing here while `check_import_blocks` reports its own finding for the same block (pin 3.11).
- A record a reader refuses: the data rule reports 1 finding at `CODEBASE_MANIFEST.json`, the cross-check reports
  only its 2 `resource` facts, so a refused record names no marked unit (pin 3.12).
- A partial run through `write_merged_records`: the declared kitchen-sink run is the codebase and `address_objects.xml`
  is the second run; the merged record names 11 rows and marks 10 units, the second run's own unit
  `shared_45ca31c3` states no value, the reader reads 41 `import` blocks and all 41 are in marked units outside the
  run's unit set, and the rule reports 8 facts, all at the `resource` kind and all naming the run's own unit; the data
  rule reads the merged record clean (pin 5.2).
- The corpus: the plain-run facts pins 4.3 and 4.4 read are the 19 facts on 8 fixtures, 3 + 15 + 1 by category, and
  they do not move, because a corpus pin reads a run that declares no pair. Reading the same corpus with the pairs each
  fixture's own rows name adds the `import` kind for the marked units: 21 `resource` facts and 18 `import` facts.
- Gate, single-threaded, one process, no parallel plugin: `ruff check .` clean at `py310` with the 120-character
  line length; `ruff format --check .` clean on 115 files; `python3 tools/check_documents.py` reports no finding;
  `python3 -m pytest -p no:cacheprovider` measures 1,903 passed and 4 `tflint` skips in 55 test modules, against the
  2026-11-27 record of 1,897 passed and 4 skips, so the 6 new pins in `tests/test_round_trip.py` are the whole move.

### Gate measurement

Run single-threaded, in one process, with no parallel plugin:

1. `ruff check .` clean at `py310` with the 120-character line length.
2. `ruff format --check .` clean on the measured file count.
3. `python3 tools/check_documents.py` reports no finding.
4. `python3 -m pytest -p no:cacheprovider` reports no failure, with the counts above.
