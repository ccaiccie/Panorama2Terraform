# Agent Status

## Current position (main, the shape-word commit coupling stated at its owner, 2026-11-27)

This piece is the process-debt piece that closes the `backlog.md` entry "The rule that a shape-word change moves
two pins in the same commit has no owner statement", complete on main, 2026-11-27, and committed, so its record
lives in the git history.

- What changed: `docs/CODEBASE_ASSEMBLY.md` §9 rule 10 states the commit rule in the shortest wording that states
  it: a change to the word one of `resource_mapping.VALUE_VARIABLES`'s rows states moves the two pins that read
  the table in the same commit, because both read the word through the table and neither holds a name list. The
  statement names the two pins,
  `tests/test_variables.py::test_the_declaration_set_is_the_names_the_run_named` and
  `tests/test_variables.py::test_a_variable_block_is_sensitive_when_the_table_marks_its_name_reference_only`, and
  the pin that reads the routing word set `SHAPE_WORDS`,
  `tests/test_protocol_object.py::test_value_shape_is_the_reader_inverse_for_every_shape_word`.
- The entry named `SHAPE_WORDS` as the owner of the word set the two pins read, and the reading does not agree
  with that. The two pins read the words of `VALUE_VARIABLES` through the constants that table states
  (`REFERENCE_ONLY` and `OPERATOR_SUPPLIED`); `SHAPE_WORDS` is the word set of the three routing shape tables and
  no pin in `tests/test_variables.py` reads it. `tests/test_variables.py::_reference_names`, the helper both pins
  read, states `string_list` as a string constant. The rule written at §9 states what the code does, and the
  disagreeing part is recorded as an open finding in `backlog.md` rather than written as a rule.
- `docs/WATCHED_RULES.md` §16 names the owner statement instead of stating the rule, and the entry is removed from
  the §23 open list. `docs/README.md` is unchanged: the owner table row that names `WATCHED_RULES.md` as the index
  already covers the rule, and that table names no separate owner for it.
- The measurement, offline, on the tree with a temporary change that was then reverted: the two pins ran as 6 pins
  and passed before any change. With a word no row uses added to `SHAPE_WORDS` the two pins answered unchanged,
  6 pins passed, and one pin moved in the five modules that read the shape tables and the value table, 137 pins
  and 1 failed: that pin compares its own sample dict with the set. With one row's word changed, the same two
  pins both answered for the same case in the same change, so both moved together: 6 pins, 2 failed and 4 passed,
  on `kitchen_sink`, the only case with a certificate entry. No pin body and no test module body was changed, no
  new pin was added, and no temporary file was committed. `src/` holds no change from the measurement.
- The entry closes, so its record lives in the git history: the entry is removed from the process-debt list in
  `backlog.md`, and the bullet is removed from the open list in `to-do.md`. The "Permanent rules have no owner
  document" entry is unchanged, because the shape-word rule was its own entry there and not one of its open
  findings.
- Gate, measured 2026-11-27 single-threaded in one process with no parallel plugin, on the tree that holds this
  work: `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on the
  115 files it reads, `python3 tools/check_documents.py` reports no finding in 9.5 s, and
  `python3 -m pytest -p no:cacheprovider` exits 0 with 1,897 passed and the same 4 `tflint` skips, so 1,901 pins
  in 55 test modules, in 263.75 s. Run times on this machine move between runs, so each figure here is one
  measurement. The check was re-run after this status record was written and reported no finding in 9.7 s. No pin
  changed, so no pin count or test module count moved. No committed golden byte moved.
- The baseline this piece started from was the plan check's cache-fact piece's measurement, 2026-11-27: 1,897
  passed and 4 `tflint` skips, so 1,901 pins in 55 test modules, `ruff format --check .` clean on 115 files, and
  no document finding.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `docs/README.md`, `docs/WRITING_RULES.md`, `docs/CODEBASE_ASSEMBLY.md` §9, `docs/WATCHED_RULES.md`
  §13, §16 and §23, `tests/test_variables.py`, `tests/test_protocol_object.py`, `tests/test_site_data.py`,
  `src/resource_mapping.py`, `tools/check_documents.py`.
- The next piece: the Epic 14 pieces, each of which needs a decision before it can be written, and the open
  process-debt items in `to-do.md`, which now exclude the closed shape-word piece. The two names the routing word
  set is read through, the pin's own sample dict and the string constant in `_reference_names`, stay open in
  `backlog.md`. No decision was taken by this piece, so no Epic 14 piece became writable by it.

## Rules to keep when writing documents

The writing rules have an owner document, `docs/WRITING_RULES.md`, named by `docs/README.md` and by the root index.
This file keeps the status and the links and states no writing rule of its own.

## Test gate and CI

The gate and CI rules have an owner document, `docs/GATE_AND_CI.md`, named by `docs/README.md` and by the root index.
This section keeps the status, the links and the measurements recorded here, and states no rule of its own. The gate
size, the shared test definitions, the Python floor, the missing-binary skip and the one-owner rule for the tool pins
are read through that document, and the layout and the rule that the full run is the default gate are read through
`docs/ARCHITECTURE.md` §1.1. The rule that a wording check lives in `tools/check_documents.py`, which the test set
does not read, is read through `docs/WRITING_RULES.md` rule 4.

- Status, measured 2026-11-27 on the tree that holds this piece, single-threaded in one process with no parallel
  plugin: `ruff check .` clean, `ruff format --check .` clean on 115 files, `python3 tools/check_documents.py` reports
  no finding in 9.5 s, and `python3 -m pytest -p no:cacheprovider` exits 0 with 1,897 passed and 4 `tflint` skips,
  so 1,901 pins in 55 test modules, in 263.75 s. Run times on this machine move between runs, so each figure here is
  one measurement. The measurement this piece made was taken on a temporary change to `src/resource_mapping.py` that
  was then reverted, so the gate was measured on the tree that holds only the document edits.
- No pin changed by this piece, so the pin count and the test module count did not move. The pin that holds the
  index rule is `tests/test_layout.py::test_the_indexes_name_every_document_under_them`, and it reads the documents
  through the index that owns `docs/`.
- Binary measurements on this machine: `tflint` is absent, so the four skips are the four `tflint` pins in
  `tests/test_sanity_gate.py`, and `terraform` is present at 1.16.2, so the provider-schema pins ran. A gate number
  measured on the CI line names the CI version, and the CI-line measurement is recorded in `backlog.md`.

## Watch for the shape tables and the write path

The rules are in their owner document, `docs/WATCHED_RULES.md`, named by `docs/README.md` and by the root index, which
`tests/test_layout.py::test_the_indexes_name_every_document_under_them` holds. This section keeps the links and states
no rule, so a rewrite between sessions cannot lose one: each entry in that document names the owner that states the
rule, or names the test module that states it as a test-set fact, and the pin that holds it where a pin exists.

The sections that document indexes: §1 the shape table, §2 the corpus read set, §3 the fixture assembler, §4 the
identity key, §5 the console line, §6 the report line and the captured part, §7 the destination one entry takes, §8 the
two file sets, §9 the write boundary, §10 the two unit sets, §11 the gate readers, §12 the `.tf` set, the plan check and
the cache, §13 the three routing shape tables, §14 the placement key and the location sub-block, §15 the device fact,
the site record and the generated file inventory, §16 the value shape, the reference field and the naming rule, §17 the
import position for the rule types, §18 the prune action, §19 the splitter, §20 the byte rule, §21 path 2 and the scans
that pin an absence, §22 the cycle fixture, and §23 the rules that stayed open in `backlog.md`.

Three rules are test-set facts with no `src` module owner, so the test module that states them is named as their owner:
the fixture-assembler rule (§3), the corpus-scan rule (§2), and the cycle-fixture rule (§22).


## The version pins (planning, 2026-11-22)

This work was planned in the `pin-update` worktree, which merged into main on 2026-11-23. Nothing was pinned at the
time of the plan: the decisions are in `PLAN.md`, the pieces are in `to-do.md`, and `acceptance.md` holds the
criteria and the measurements the decisions rest on.

The measurements taken 2026-11-22, single-threaded, in `/tmp/opencode`:

- `terraform providers schema -json` answers byte for byte the same for provider 2.0.14 and 2.0.15: 2,146,209
  bytes, md5 `dfab791bae568bdd5ccdc69ca066a5b4`. So the provider move changes no measured provider fact and changes
  only the bytes the pin states.
- The 17 golden unit directories validate on provider 2.0.15 with Terraform 1.16.2, and the same 17 validate with
  Terraform 1.17.2, so the action grammar is accepted on both lines.
- `tests/tflint/probe.json` reproduces byte for byte on tflint v0.66.0 with the bundled ruleset v0.17.0, for the
  probe at either provider version, read through the flags `sanity_checks.TFLINT_FLAGS` and
  `sanity_checks.TFLINT_RULE_FLAG` state.
- The gate answers the same on the pinned tool versions as on the newer ones, apart from the one ruff finding listed
  in `backlog.md`.

The two decisions, taken 2026-11-22: the floor is `>= 1.16` with CI at 1.16.7, so no statement in the documents
reaches past what was measured, and the Terraform minimum gets one owner the way the provider version has one. The
pieces are 12A.1 to 12A.3 in `to-do.md`. The gate baseline this task starts from is the Piece 11C.1 measurement in the
Current position above; the measurements below were taken on the tree before Piece 11C.1 landed.

## Position in the `import-pairing` worktree (Epic 14 planning, 2026-11-23)

Epic 14, the blocks a run binds to the live config, is planned in the `import-pairing` worktree on branch
`import-pairing`, based on main `c845f07`. The design record is `docs/IMPORT_BINDING.md`, the pieces are in
`to-do.md`, the criteria are in `acceptance.md`, and the facts that need a live target are in `backlog.md`. No
decision is taken, so no piece can be written from one yet, and no `src/` file is touched until a piece lands. The
shared tracking markdown needs a manual join against main at merge.

What the record states, measured offline: the binding decision is run-wide and reaches no record, so a later run
cannot read it back and no gate rule can name a unit that should have written blocks; the address half is already
stable across runs; no id can name a device because an id states only what the block states; the four
`*_policy_rules` types cannot be bound with the shape the emitter writes; a read-through name is never bound; the
whole-block fact is measurable today and has no name and no owner; the change half of a plan is not the tool's
output; the mode cannot ride on the selection; a mode field is a shape change, so the committed rows move with it.

The nine pending decisions are in the record §2, each naming what it needs: the mode values and the level, the
mode's owner, the declaration rule, the whole-block fact's name and owner and severity, the completeness half, the
device fact, the rule types, the read-through order, and permanence. One Terraform behaviour stays a decision to
take on measurement, because a pin cannot read it without a device.

Gate, measured 2026-11-23 single-threaded on the tree that holds this work: `ruff check .` clean at `py310`,
`ruff format --check .` clean on the 110 files it reads (81 Python, 29 markdown),
`python3 tools/check_documents.py` reports no finding, `python3 -m pytest` in one process exits 0 with 1,796
passed and the same 4 `tflint` skips in 256.8 s, the same counts as the main baseline this branch starts from,
because no test and no `src/` file changed. `tflint` is absent, so the 4 skips are the `tflint` pins in
`tests/test_sanity_gate.py`; `terraform` is present, so the provider-schema pins ran. The new document is named in
the `docs/README.md` index and carries its owner row, which
`tests/test_layout.py::test_the_indexes_name_every_document_under_them` holds.

Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
`commit.md`, `docs/README.md`, `docs/INPUT_SHAPES.md` for the record shape, `docs/CODEBASE_ASSEMBLY.md` §7 and
§13, `docs/ARCHITECTURE.md` §3.2 and §4.6, `docs/MULTI_RUN_CODEBASE.md` §1 rules 1 and 2,
`src/import_blocks.py`, `src/rule_data.py`, `src/unit_manifest.py`, `src/ownership.py`, `src/entry_coverage.py`,
`src/codebase_state.py`, `src/sanity_checks.py`, `tools/check_documents.py`, `tests/test_layout.py`.

The next step is the acceptance review of the criteria, then the first decision, which is whether the mode stops at
the unit (record §2 decision 1). The second decision is the shape cost in fact 11, because it names the committed
files a piece would move. `acceptance.md` holds the Epic 14 criteria until the first piece lands.

Merge, 2026-11-23: the branch merged into main at `9fe33c7` with a merge commit, so the Epic 14 pieces run on main
and the `import-pairing` worktree holds no further work. No manual join was needed, because main had not moved past
`c845f07`, the commit the branch was based on. Neither was pushed. The gate re-measured 2026-11-23 single-threaded
on the merged tree: `ruff check .` clean at `py310`, `ruff format --check .` clean on the 110 files it reads,
`python3 tools/check_documents.py` reports no finding, and `python3 -m pytest` in one process exits 0 with 1,796
passed and the same 4 `tflint` skips in 271.5 s, the same counts as the measurement above, because no test and no
`src/` file changed by the merge.
