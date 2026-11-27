# Agent Status

## Current position (main, the watched-rule index, 2026-11-27)

This piece is the documents-only process-debt piece, complete on main, 2026-11-27, and committed, so its record lives
in the git history. The name was taken by the operator on 2026-11-27 as `docs/WATCHED_RULES.md`, and the watched rules
moved out of this file into that document, which is an index: one entry per rule, each entry the link to the owner that
already states the rule and the pin that holds it where a pin exists. `docs/README.md` names it in the index and in the
owner table, and the root index names it. No `src` file changed and no test module body changed.

- What the document holds: 22 sections that index the watched rules, and the section that records the rules that stayed
  open. The three rule sets that have owner documents are the writing rules in `docs/WRITING_RULES.md`, the gate and CI
  rules in `docs/GATE_AND_CI.md`, and the rules this document indexes. The document states no rule of its own, states no
  test count, and restates no row of the input shape table, so it is the links.
- Rules that moved to a named owner, with the owner the index names: the shape table rules to `docs/INPUT_SHAPES.md` §3
  and `src/input_shapes.py`; the identity key rule to `docs/ARCHITECTURE.md` §5 and `src/state_coverage.py`; the console
  line rule to `docs/ARCHITECTURE.md` §3.2 and `src/container_coverage.py`; the report line and the captured part to
  `src/entry_coverage.py` and `docs/COVERAGE_MATRIX.md` §Row schema; the destination rule to `docs/ARCHITECTURE.md`
  §3.2; the two file sets to `docs/CODEBASE_ASSEMBLY.md` §14; the write boundary to `docs/MULTI_RUN_CODEBASE.md` §6; the
  two unit sets to `docs/MULTI_RUN_CODEBASE.md` §5; the gate readers to `docs/ARCHITECTURE.md` §4.6 and
  `docs/CODEBASE_ASSEMBLY.md` §7; the three routing shape tables to `docs/ARCHITECTURE.md` §4.9, §4.10 and §4.11; the
  placement key and the location sub-block to `docs/TEMPLATE_STACK_DEPLOYMENT.md` §3; the device fact and the site
  record to `docs/TEMPLATE_STACK_DEPLOYMENT.md` §4; the value shape, the reference field and the naming rule to
  `docs/ARCHITECTURE.md` §4.3 and §5 and `docs/CODEBASE_ASSEMBLY.md` §5 and §9; the rule types to
  `docs/CODEBASE_ASSEMBLY.md` §10; the prune action to `docs/ARCHITECTURE.md` §3.3; the splitter to
  `docs/DEVICE_GROUP_SPLITTING.md` §The join rule; the byte rule to `docs/ARCHITECTURE.md` §6; path 2 and the scans that
  pin an absence to `docs/API_CONVERSION_PATH.md` §7 and §8.
- Three rules are test-set facts with no `src` module owner, so the test module that states them is named as their
  owner, and the document says so: the fixture-assembler rule, read through `tests/test_build_kitchen_sink.py`, the
  corpus-scan rule, read through `tests/conftest.py::corpus_fixtures`, and the cycle-fixture rule, read through
  `tests/fixtures/reference_cycle.xml` in `tests/test_reference_edges.py`.
- Rules that stayed open in `backlog.md`, because they have no owner statement and cannot move without restating an
  owner: the console-line pin's module list against the owner document's list of kinds that print; the five scans that
  read five exception lists instead of one table, including the writer scan's exclusion set; the printed fixture set
  stated as prose, so no pin holds its size; the two license counts read from the working tree; and the shape-word
  commit coupling, which has no owner statement and no measurement. The `docs/ARCHITECTURE.md` citation in the printed
  fixture set entry is corrected from §5.1 to §5, because §5 has no subsections.
- The pin that moved: `tests/test_layout.py::test_the_indexes_name_every_document_under_them`, the pin that holds the
  index rule, now reads `docs/WATCHED_RULES.md` through the docs index. No pin was added, no pin body changed, and no
  test module changed. Every pin name the document writes exists in its module, read through
  `tools/check_documents.py` check 1, which accepts a helper name because it collects every `FunctionDef` and every
  top-level assignment, so `tests/test_entry_coverage.py::_parse_every` and `tests/test_variables.py::_reference_names`
  are claims the check reads.
- Gate, measured 2026-11-27 single-threaded in one process with no parallel plugin, on the tree that holds this work:
  `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on the 115 files it
  reads, which is one more than the 114 of the previous piece because of the new markdown document,
  `python3 tools/check_documents.py` reports no finding, and `python3 -m pytest -p no:cacheprovider` exits 0 with
  1,897 passed and the same 4 `tflint` skips, so 1,901 pins in 55 test modules, in 380.18 s, measured on the tree that
  holds the tracking files; the same set measured 332.77 s before they were written, so the counts agree and only the
  time moved. Run times on this machine move
  between runs, so each figure here is one measurement. The pin count and the test module count did not move. `tflint`
  is absent on this machine, so the four skips are the four `tflint` pins in `tests/test_sanity_gate.py`, and
  `terraform` is present at 1.16.2, so the provider-schema pins ran. No committed golden byte moved.
- The baseline this piece started from was the gate and CI piece's measurement, 2026-11-27: 1,897 passed and 4 `tflint`
  skips, so 1,901 pins in 55 test modules, `ruff format --check .` clean on 114 files, and no document finding.

Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
`commit.md`, `README.md`, `docs/README.md`, `docs/WRITING_RULES.md`, `docs/GATE_AND_CI.md`,
`tools/check_documents.py`, `tools/README.md`, `tests/test_layout.py`, `tests/conftest.py`,
`docs/ARCHITECTURE.md` §1.1, §3.1, §3.2, §3.3, §4.3, §4.6, §4.9, §4.10, §4.11, §5 and §6, `docs/INPUT_SHAPES.md` §2 and
§3, `src/input_shapes.py`, `docs/COVERAGE_MATRIX.md` §1 and the row schema, `docs/CODEBASE_ASSEMBLY.md` §3, §5, §6, §7,
§8, §9, §10, §11 and §14, `docs/MULTI_RUN_CODEBASE.md` §2, §5 and §6, `docs/TEMPLATE_STACK_DEPLOYMENT.md` §3 and §4,
`docs/API_CONVERSION_PATH.md` §3, §5, §7 and §8, `docs/DEVICE_GROUP_SPLITTING.md` §The join rule,
`docs/USAGE_GUIDE.md`, `docs/IMPORT_BINDING.md` §2, and the test modules the index names pins in:
`tests/test_input_shapes.py`, `tests/test_build_kitchen_sink.py`, `tests/test_state_coverage.py`,
`tests/test_shadow_coverage.py`, `tests/test_container_coverage.py`, `tests/test_entry_coverage.py`,
`tests/test_property_coverage.py`, `tests/test_reports.py`, `tests/test_write_path.py`, `tests/test_unit_manifest.py`,
`tests/test_round_trip.py`, `tests/test_sanity_gate.py`, `tests/test_data_file_gate.py`, `tests/test_import_blocks.py`,
`tests/test_protocol_object.py`, `tests/test_filter_containers.py`, `tests/test_certificate_blocks.py`,
`tests/test_scope_objects.py`, `tests/test_site_data.py`, `tests/test_variables.py`, `tests/test_commit_actions.py`,
`tests/test_split_device_groups.py`, `tests/test_reference_edges.py`, `tests/test_multi_vsys_location.py`,
`tests/test_dependency_wiring.py`, `tests/test_rule_data.py`, `tests/test_provenance.py`,
`tests/test_coverage_matrix.py`, `tests/test_source_fetch.py`, `tests/fixtures/reference_cycle.xml`.

The next piece: the Epic 14 pieces, each of which needs a decision before it can be written. Piece 14B.1, the device
serial fact for a bound unit, is complete on main, 2026-11-27, and committed, so its record lives in the git history.
Piece 14B.2, the rule types, is blocked on decision 7 and on the F3.5 rulebase value, and Piece 14B.3 needs decision 8
and the built-in name table, so both stay open in `to-do.md`. Decisions 5 and 9 are untaken, so the completeness half
and permanence stay open in Phase 14C. The live-target serial stays in `backlog.md`. Decisions 1, 2, 3, 4 and 6 are
taken, so the pieces that read them landed in Phase 14A. This piece took no decision, so no Epic 14 piece became
writable by it.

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
  no finding, and `python3 -m pytest -p no:cacheprovider` exits 0 with 1,897 passed and 4 `tflint` skips, so 1,901
  pins in 55 test modules, in 380.18 s, measured after the tracking files were written; the same set measured
  332.77 s before they were written and 357.30 s at the final run, so the counts agree and only the time moved. Run times on this machine move between runs, so each figure here is one
  measurement.
- The pin count did not move, and the test module count stayed 55. The format file count moved from 114 to 115 with the
  new markdown document. The pin that holds the index rule is
  `tests/test_layout.py::test_the_indexes_name_every_document_under_them`, and it reads the new document through the
  index that owns `docs/`.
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
