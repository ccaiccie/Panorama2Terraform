# Agent Status

## Current position (the `tracking-cleanup` worktree, the tracking markdown cleared of completed work, 2026-12-04)

The pass is merged into main at `bc85cc2`, a fast-forward from `388268a`, in three commits: the wordings the tree
contradicted, the tracking markdown, and the review findings. The merge is the review's part, so the branch
`tracking-cleanup` and main point at the same commits and the worktree holds no work main does not; nothing is
pushed. The pass reads no rule and writes no rule wording: it changes the tracking markdown, the documents, and four
wordings outside them, so no golden byte moves and no pin moves. Its criteria are in `acceptance.md`.

What the pass removed, and where the removed record lives now:

- `PLAN.md` — Epic 17's planning section, which the tree reads as complete through
  `docs/API_DOCUMENTATION_AND_MOCKS.md` §5; Epic 18's landed piece detail; and Epic 14's landed phase detail. The
  file keeps the current state, the goals, and the Epic 14 record with the open decisions: decision 7, which
  `docs/IMPORT_BINDING.md` §2 states as untaken, and the three populations the cross-check cannot join. Decision 9 is
  taken, so it is not an open decision here; the wording that read it as open is removed.
- `to-do.md` — the three completed Epic 18 piece records, the three closed process-debt records, and the layout-rule
  list, which restated owners (`docs/ARCHITECTURE.md` §1.1, `docs/README.md`, `docs/WRITING_RULES.md`).
- `backlog.md` — four entries that stated a finding as closed (`Permanent rules have no owner document`,
  `Negative pins read names, not behaviour`, `The pattern measurement in tests/conftest.py …`, and the two
  gate-check tables), and the paragraph that stated the 2026-11-11 and 2026-11-12 audits as closed. The work-id pass
  stays open, because it reaches 25 `src/` modules and 56 of the 58 test modules over 1,822 comment and docstring
  lines.
- `agent-status.md` — the historical piece records, which the git history holds.

Epic 18 is complete: the table, the read, the print, the fixture, the goldens, the gate rule and the pins that read
its findings landed in the pieces before this pass, and the pieces that completed it were the gate measurement and
the tracking markdown, which are this pass.

What the pass changed in the wordings the tree contradicted:

- `src/resource_mapping.py` — the module header read `PROFILE_SHAPE` as six containers and named no `FILTER_SHAPE`
  or `LOG_FORWARDING_SHAPE`; both are now named, and the table-object comment reads "the five shape tables" against
  the five `ShapeTable` objects that follow it.
- `src/sanity_checks.py` — the `check_profile_blocks` docstring read "the other three shape-table rules"; the other
  four are `protocol_object`, `filter_blocks`, `certificate_blocks` and `log_forwarding_blocks`.
- `src/panorama_to_terraform.py` — the report comment read log forwarding and zone protection as unparsed bodies;
  both containers are emitted, and the only type `NOT_EMITTED_TYPES` holds is `panos_schedule`.
- `tests/test_certificate_blocks.py` — the module docstring read the one-shape-owner rule as covering three tables;
  `tests/test_protocol_object.py::test_the_table_is_the_only_shape_owner` reads five.
- `docs/ARCHITECTURE.md` §4.6, §4.12 and `docs/WATCHED_RULES.md` §13 — three counts of "the other three tables",
  each against a paragraph in the same document that reads five tables.
- `docs/ARCHITECTURE.md` §10 — a pin claim that named a name no test module defines;
  `tests/test_import_blocks.py` defines `test_a_run_that_declares_no_pair_writes_the_golden_bytes`. `tools/check_documents.py`
  check 1 reads a claim as `tests/<module>.py::<name>` on one line, so the shorthand on its own line is not read.
- `docs/RESOURCE_MAPPING.md` — two rows read virtual-wire and TAP as having no resource type; the pinned provider
  declares `panos_virtual_wire` as a resource and as a data source, so the rows state the print shape and point at
  the open emit choice.
- `docs/MIGRATION_GUIDE.md` §Common issues — the row read profile bodies as report-only; they print as blocks, so
  the row states what a profile group prints (member names as plain names, not references).
- `README.md` — the cannot-emit list held log forwarding profiles, which `src/container_coverage.py` reads as
  `emitted`; the output tree and the `docs/USAGE_GUIDE.md` file table name neither
  `log_forwarding_profiles.tf`. Both hold it now.
- `README.md` §Post-run sanity gate and `docs/USAGE_GUIDE.md` §Post-run sanity gate — both tables stopped at
  `certificate_blocks`; both now name `profile_blocks` and `log_forwarding_blocks` in the `CHECK_ORDER` position, so
  the four gate tables (`README.md`, `docs/USAGE_GUIDE.md`, `docs/ARCHITECTURE.md` §4.6, and the
  `src/sanity_checks.py` header table) name the same 21 rules in the same order. `tools/check_documents.py` has no
  check for a gate table's completeness, so a stale table passes it, and no pin holds one.

What the review pass found and corrected on the same tree:

- `PLAN.md` — the open-decisions list still held decision 9, which `docs/IMPORT_BINDING.md` §2 states as taken.
- `to-do.md` — the pass was written as a completed record in the file that holds open work, and it stated that the
  pass changed no `src/` file and no `tests/` file, which commit `3fa679d` contradicts. It is now written as this
  file's current feature.
- `docs/ARCHITECTURE.md` §4.13 and `docs/WATCHED_RULES.md` §13 — both read the log forwarding area as report-only,
  against `src/container_coverage.py`, which reads that container `emitted`. `log_settings.tf` is one of the
  comment-only `.tf` files a run no longer writes, which `tests/test_real_or_report.py` holds as an absence.
- `docs/IMPORT_BINDING.md` §2 item 11 — the dated measurement stated a golden file count as current content.
- `acceptance.md` — the work-id rule was attributed to `docs/WRITING_RULES.md` rule 5, which is the claim rule; the
  owner is `DRAFT.md` rule 13.
- `backlog.md` — the whole-set measurement the process-debt entries were written against is a dated record, so it is
  not restated; two entries named no owner (`docs/ARCHITECTURE.md` §4.4 for policy chains,
  `container_coverage.CONTAINER_TABLE` for a destination kind); the protocol entry stated two features as closed and
  restated the six rows row by row, which `docs/WRITING_RULES.md` rule 1 forbids, so it now names the owner documents
  and states only the choice-level gaps that stay.
- The review confirmed the four gate tables name the same 21 `CHECK_ORDER` rules in the same order, that every pin
  name the changed markdown states resolves, that `tests/golden` holds 88 `.tf` files and no data file with no byte
  moved, that no document states a test count, and that the pass wrote no work id into a comment, help text or printed
  output and left no half-rewritten comment.

Gate, measured 2026-12-04 single-threaded on the tree that holds this work: `ruff check .` reports no finding,
`ruff format --check .` reports no finding on 120 files, `python3 tools/check_documents.py` reports no finding, and
`python3 -m pytest -p no:cacheprovider` exits 0 with 2,043 passed and 4 skipped, so 2,047 pins in 58 test modules.
The review re-ran the gate on the same tree and measured the same figures, in 386.51 s, then 301.39 s after the
review fixes; run times on this machine move between runs, so each figure is one measurement and no measurement file
is committed. Measured on main after the merge, `ruff format --check .` reports no finding on 121 files, one more
than the tracked tree reads, because the untracked `AGENTS.md` at the root is a file ruff reads and `gitignore` does
not exclude it; the 120 figure is the tracked tree. The pinned 0.17.6 binary was read from `/tmp/opencode/ruff17venv`,
because the binary on this machine answers 0.16.10; the venv had to be recreated, so the pinned binary is not held on
this machine between sessions. `tflint` is absent, so its pins skip, and Terraform here is 1.16.2 while CI pins
1.16.7. No pin count, no test name, and no golden byte moved: `tests/golden` holds 88 `.tf` files and no data file,
and the sha256 of every golden file agrees with `git show 388268a:<file>`, and `git diff 388268a..HEAD` touches no
golden file.

Files this pass read: `DRAFT.md`, `REVIEW.md`, `PLAN.md`, `to-do.md`, `backlog.md`, `acceptance.md`, `commit.md`,
`README.md`, `docs/README.md`, `docs/ARCHITECTURE.md` §4.6, §4.12, §4.13 and §10, `docs/WATCHED_RULES.md` §1 and
§13, `docs/WRITING_RULES.md`, `docs/GATE_AND_CI.md`, `docs/USAGE_GUIDE.md`, `docs/MIGRATION_GUIDE.md`,
`docs/RESOURCE_MAPPING.md`, `docs/COVERAGE_MATRIX.md`, `docs/IMPORT_BINDING.md` §2, `docs/API_DOCUMENTATION_AND_MOCKS.md`
§5, `tools/check_documents.py`, `tests/test_layout.py`, `tests/test_import_blocks.py`,
`tests/test_certificate_blocks.py`, `tests/test_protocol_object.py`, `src/resource_mapping.py`,
`src/sanity_checks.py`, `src/container_coverage.py`, `src/panorama_to_terraform.py`, `tests/test_real_or_report.py`,
and `tests/golden`.

The main tree holds an untracked `AGENTS.md` at the root. The instruction set the root index names is `DRAFT.md` and
`REVIEW.md`, so the index pin reads no name for that file, and `tools/check_documents.py` does not read it either.

What the next agent works on: the open pieces in `to-do.md` — 14B.2, blocked on decision 7 and on the live rulebase
value and position, and 14D, the virtual-wire emit choice — and the decisions that need a choice rather than a
measurement, listed there. In `backlog.md`: the work-id pass over the comment lines, the error-code data table, the
four decisions, and the live-target facts. The gate tables in `README.md` and `docs/USAGE_GUIDE.md` are complete as
of this pass, so nothing about them stays open.
