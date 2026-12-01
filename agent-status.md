# Agent Status

## Current position (main, the fourth shape table and its pins, 2026-12-01)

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
  `-` spelling rule.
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
- What stays open, each needing its own decision before a piece can be written: the zone protection body fields;
  `network/virtual-wire` and `network/vlan`, which need a rule that reads a value from a place a row cannot name;
  the stale claim in `tests/fixtures/interfaces_ethernet.xml` that the provider has no virtual-wire resource type,
  which a documents-only piece can fix; and the blocked live facts in `backlog.md` and `docs/IMPORT_BINDING.md` §2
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
  held as the row shape and as an absence.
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
  No committed golden byte moved: `tests/golden` holds no data file, only 87 `.tf` files, and the digest of the
  committed set equals the digest of the working set, so the table changes no printed byte and no report byte.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `docs/README.md`, `docs/WRITING_RULES.md`, `docs/ARCHITECTURE.md` §1.1, `docs/WATCHED_RULES.md` §21 and
  §23, `README.md` §Testing, `tools/check_documents.py`, `tests/conftest.py`, `tests/test_layout.py`,
  `tests/test_reference_edges.py`, `tests/test_write_path.py`, `tests/test_variables.py`,
  `tests/test_container_coverage.py`, and `tests/test_unit_manifest.py`.

## Previous position (main, the console-line pairing tie written, 2026-11-28)

The process-debt item "the two lists with nothing tying them together" is closed, so this piece's detail lives in the
git history and `to-do.md` keeps only the items that still need a decision.

- The decision, recorded at its owner `docs/ARCHITECTURE.md` §3.2: the tie is data in one table,
  `src/container_coverage.py` rule 5 (`PRINTING_KINDS`), one row per kind that prints with the module that prints it,
  read as data by the pin that holds the shape, and §3.2 names the table instead of holding a list of its own. A pin
  cannot read document wording (`docs/WRITING_RULES.md` rule 4), so the document half of the tie is the naming of the
  owner, and the code half is the pin holding the table against the call sites in the code.
- What the measurement showed, read through `ast` over the `src/` set before the piece: the pin's text scan named
  three modules, while §3.2 named five kinds. `entry_coverage.py` prints two kinds, and the fifth kind prints through
  `container_coverage.py` itself, which the scan could not see because the owner calls its own function without the
  module prefix. Five kinds, four modules, five call sites, one call site per kind, so the table needs one row per
  kind and the pin reads the call sites through `ast`.
- What changed in `src/`: `PRINTING_KINDS`, the five rows stated as data, and rule 5 stated in the module docstring.
  Nothing else moved; the shape function, the prefix and the warning marker are unchanged, so no printed byte moves.
- What changed in the pin `tests/test_container_coverage.py::test_the_console_line_shape_is_stated_in_one_place`: the
  hand-written name list is gone, and the pin reads the table as data, refuses a table written as a build, and holds
  the table against the call sites in both directions. What it already held is kept: one function states the shape, no
  other module builds the prefix, the three report-only scans state no console wording, and no printing module defines
  a second shape. No pin was added and no pin was renamed, so no document claim moved and no count moved.
- `tools/check_documents.py` check 4 gained the phrase that §3.2 names the table, which is the document half of the
  tie and is a document review, not a pin.
- Documents: `docs/ARCHITECTURE.md` §3.2 names the table and holds no list of the kinds, and the §1 module row names
  §3.2; `docs/WATCHED_RULES.md` §5 names the table as the owner of the pairing, its open-finding row is removed, and
  the §23 entry closes; `backlog.md` keeps no copy of the closed finding, and the entry that names the exact phrases
  check reads is re-cited by check number because a line range moves on any edit to the script. `README.md` is
  unchanged, because §Testing names each module once and names no pin.
- Gate, measured 2026-11-28 single-threaded in one process with no parallel plugin, on the tree that holds this work:
  `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 115 files,
  `python3 tools/check_documents.py` reports no finding, and `python3 -m pytest -p no:cacheprovider` exits 0 with
  1,903 passed and the same 4 `tflint` skips, so 1,907 pins in 55 test modules, in 403.60 s. No count moved against
  the 2026-11-28 measurement of piece 14C.2, because one pin body changed and no pin was added. Run times on this
  machine move between runs, so each figure here is one measurement. No committed golden byte moved, because
  `tests/golden` holds no data file, only 87 `.tf` files, and the table changes no printed byte and no report byte.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `docs/README.md`, `docs/WRITING_RULES.md`, `docs/ARCHITECTURE.md` §1 and §3.2,
  `docs/WATCHED_RULES.md` §5 and §23, `README.md` §Testing, `tools/check_documents.py`, `src/container_coverage.py`,
  `src/entry_coverage.py`, `src/shadow_coverage.py`, `src/split_device_groups.py`, `tests/test_container_coverage.py`,
  and the pins in `tests/test_property_coverage.py`, `tests/test_reports.py`, `tests/test_state_coverage.py` and
  `tests/test_split_device_groups.py` that name the changed pin.

## Previous position (main, decision 5 taken and the completeness half written, 2026-11-28)

Piece 14C.2, `docs/IMPORT_BINDING.md` §2 decision 5 and the rule it lands in
`src/sanity_checks.py::check_round_trip`, complete on main, 2026-11-28, and committed with this record, so the piece's
detail lives in the git history.

- The decision: the completeness half for a bound unit is the same rule as the round-trip cross-check, read at the
  `import` kind for the units the record marks, and not a second rule. The reasoning is what the code can read: the
  half needs a block reader, an entry set, a join, a scope, a unit set, a destination, a marked set and a severity,
  and each of those already has one owner — `sanity_checks.blocks`, `entry_coverage.EntryLedger`,
  `entry_coverage.MATRIX_BY_RESOURCE`, `entry_coverage.matrix_row_for`, `unit_manifest.units`,
  `EntryLedger.destination`, `unit_manifest.marked_units` and `entry_coverage.PROPERTY_RULE` — so a second rule would
  state its own join, scope, unit set, destination and severity. Nothing in the half needs a device, so the decision
  could be taken offline.
- What changed in `src/`: `check_round_trip` reads the block set at two kinds, `resource` for every unit the run read
  rows for and `import` only for a unit the record marks with the value that writes blocks, reads the marked set
  through `unit_manifest.parse_rows`, `marked_units` and `unit_writes_blocks`, counts per unit, row and kind, and
  states the fact with the kind it read. `position` takes the name the kind's owner states, so the no-block position
  names `output_file` read from the matrix row or `import_blocks.IMPORT_FILE`, and the rule states no file name of its
  own. The rule-data branch for the four `*_policy_rules` rows is unchanged, and `check_rule_blocks` reads the name
  through the same row. No second rule, no second mode rule, no second shape rule, no second name list, no second
  destination rule and no second block reader appears, and no part of the rule reads a network.
- Pins, in `tests/test_round_trip.py`: new pins 1.9, 2.9, 2.10, 3.11, 3.12 and 5.2, and the two pins that state the
  kind the fact read, `test_a_finding_names_the_file_and_the_line_the_reader_read` (2.2) and
  `test_no_other_block_kind_enters_the_count` (3.8). The pins that read plain runs did not move, because a plain run
  declares no pair and marks no unit: `tests/test_sanity_gate.py`, `tests/test_api_path.py`,
  `tests/test_data_file_gate.py`, and the corpus pins 4.3 and 4.4.
- The measurements are in `acceptance.md`, and the module's pins hold the numbers. The consequence the pins hold: the
  fact names the kind, because for the blocks a run wrote `record_import_row` is called at the block print site, so
  the import count equals the resource count for the same row inside a marked unit, and a fact that named no kind
  would state the same fact twice.
- Gate, measured 2026-11-28 single-threaded in one process with no parallel plugin, on the tree that holds this work:
  `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 115 files,
  `python3 tools/check_documents.py` reports no finding, and `python3 -m pytest -p no:cacheprovider` exits 0 with
  1,903 passed and the same 4 `tflint` skips, so 1,907 pins in 55 test modules, in 354.68 s. Against the 2026-11-27
  baseline of 1,897 passed and 4 skips, the 6 new pins are the whole move. Run times on this machine move between
  runs, so each figure here is one measurement. No committed golden byte moved, because `tests/golden` holds no data
  file, only 87 `.tf` files, and the rule writes no record.
- What stayed open: decision 7 for the rule types, which this piece holds only as the count half; the three
  populations the rule cannot join, which `backlog.md` keeps; the read-through names fact 5 states; the entries
  outside the scan scope fact 7 states; and piece 14C.3, permanence, which needs the Terraform measurement in fact
  10. `to-do.md` keeps 14C.3 as the only open item of Phase 14C. Nothing was pushed.
- Files this piece read: `AGENTS.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`, `acceptance.md`,
  `commit.md`, `docs/README.md`, `docs/WRITING_RULES.md`, `docs/IMPORT_BINDING.md`, `docs/ARCHITECTURE.md` §1.1, §3.2,
  §4.5, §4.6 and §4.8, `docs/CODEBASE_ASSEMBLY.md` §7 and §14, `docs/MULTI_RUN_CODEBASE.md` §5,
  `docs/WATCHED_RULES.md`, `README.md` §Testing, `tools/check_documents.py`, `tests/conftest.py`,
  `tests/test_round_trip.py`, `src/sanity_checks.py`, `src/entry_coverage.py`, `src/unit_manifest.py`,
  `src/import_blocks.py`, `src/rule_data.py`.
- The next piece: 14C.3, permanence, which needs the live measurement, or decision 7, which needs the F3.5 rulebase
  value and a source that states the position a live rulebase holds. Decision 8 (the read-through order) also stays
  untaken, so no piece can be written from it.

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
