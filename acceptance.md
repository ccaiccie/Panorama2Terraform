# Acceptance criteria

This file carries the record for the current task. Completed piece records live in the git history. The epic
records stay as pointers: Epic 13's rules are in `docs/INPUT_SHAPES.md`, and Epic 14's criteria are not restated
here because that epic still has open pieces in `to-do.md` and its decisions are in `docs/IMPORT_BINDING.md` §2.

## Piece, the two tool-config decisions
(the current task, main, 2026-11-29; the `backlog.md` entries "The pre-commit hooks contradict the gate and state a
pin twice" and "`requirements.txt` holds no pin for the tool pins", read at `docs/GATE_AND_CI.md`, the owner of the
gate and CI rules)

### The decision

Part 1, the hook config: the file is removed. Four facts, each measured on the tree before the change.

1. **The hook config marks a smaller run as the default, and it writes files.** It runs only `ruff`, with `--fix`.
   `docs/GATE_AND_CI.md` gate size rules 1 and 2 state that the full run is the default gate and that a smaller run
   is an explicit command-line selection, and rule 3 states that a working loop is not a mark or a skip, so a config
   file that fixes a subset as the default is not the gate.
2. **Its denial of the format gate is stale by measurement.** `ruff format --check .` answers 115 files already
   formatted on this tree, so the one-time format pass the comment waits for is not outstanding. The format gate is
   stated by `docs/ARCHITECTURE.md` §1.1, `PLAN.md`, `README.md` §Testing, `docs/COVERAGE_MATRIX.md`,
   `docs/USAGE_GUIDE.md` and the CI job, so the contradiction closes by removing the file that stated the denial: the
   gate statement does not move.
3. **The hook's pin has no owner and nothing ties it.** `pre-commit` is pinned in no file, and the config installs it
   through `uv tool install` or `pipx`, outside the pinned set, so no file could own the hook's version, and
   `ruff==0.16.10` in `requirements.txt` is the only statement of the ruff version. A reader that tied the two would
   be a pin reading a tool-config file, a pattern the project does not have.
4. **The file is outside the layout the owner states.** `docs/ARCHITECTURE.md` §1.1 states that the root holds the
   two tool-config files, `pyproject.toml` and `requirements.txt`, and the root index names each of them. The hook
   config is a root file no index names, so it cannot be brought into the rule by removing a name from the file.

Part 2, `requirements.txt`: no entry is added.

1. Its two lines are package pins, `pytest==9.1.1` and `ruff==0.16.10`, and none of the four tool pins in
   `docs/GATE_AND_CI.md` "The tool pins and their owners" has its owner there. A Terraform or provider entry would
   state a version outside its owner, which the one-owner rule refuses.
2. Nothing in `tests/` or `tools/` reads the file, so a package pin moves by hand in the same way the Python floor
   and the CI legs move by hand. Its reader is the CI install step, which is not a pin, so no reader is added.
3. `docs/COVERAGE_MATRIX.md` is the only document that states the two package values, and it names
   `requirements.txt` as the file the values belong to, which is the shape the one-owner rule allows: a document
   names the owner it reads a value through.
4. The tracking markdown stops naming the file as a piece file, because both entries close and the decision is
   recorded at `docs/GATE_AND_CI.md`.

### The evidence, read from the code before the piece

Measured 2026-11-29 on the tree at `5adf3ae`:

- `ruff check .` is clean at `py310` with the 120-character line length, and `ruff format --check .` answers 115
  files already formatted. The hook config is not one of them: ruff reads a `.yaml` file as Python and reports
  `invalid-syntax` on its `repos:` line, so the format gate never reads it.
- No pin and no document-review check reads `pyproject.toml`, `requirements.txt`, or `.pre-commit-config.yaml`.
  `tests/conftest.py` names `pyproject.toml` only in a comment. `tools/check_documents.py` reads markdown documents
  and `src/` names. The pins that read a file's content read `src/` module sources through `ast`, the committed
  goldens, `tests/tflint/probe.json`, and the committed response set.
- `pre-commit` appears in no file other than the hook config, and `requirements.txt` holds no entry for it.
- `requirements.txt` holds two pins; `pyproject.toml` holds the floor 3.10, `target-version = "py310"`, the
  120-character line length, `testpaths`, `pythonpath` and `addopts`. Both files are named by the root index and by
  `docs/ARCHITECTURE.md` §1.1 as the two tool-config files.
- `tests/test_layout.py::test_the_indexes_name_every_document_under_them`, the one pin for the index rule, reads
  markdown names, so removing a yaml config moves no pin, and no pin lists the root's files.
- The test set holds 1,233 test functions in 55 modules, which answer as 1,905 passed with the same 4 `tflint` skips
  on this machine, where `tflint` is absent, so 1,909 pins.
- `tests/golden` holds 87 `.tf` files and no data file, and the sha256 over the committed contents read through
  `git show` is `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708`, equal to the digest of the
  working set.

### Criteria

1. `.pre-commit-config.yaml` is removed, and no file states a gate smaller than the full run: the format gate
   statement stays with `docs/ARCHITECTURE.md` §1.1, `docs/GATE_AND_CI.md`, `README.md` §Testing,
   `docs/COVERAGE_MATRIX.md`, `docs/USAGE_GUIDE.md`, `PLAN.md` and the CI job, so one statement remains.
2. The decision is recorded at `docs/GATE_AND_CI.md`, the owner of the gate and CI rules: the gate size rule that a
   hook config marks a smaller run as the default, and the tool-pin rule that `requirements.txt` holds no tool pin,
   has no reader, and so moves by hand. Each is stated as a rule a person follows when they run the commands,
   because no pin reads a tool-config file.
3. `requirements.txt` gains no Terraform or provider entry, and gains no reader, so the two package pins stay as the
   file's own content, and the tool pins keep the owners `docs/GATE_AND_CI.md` names.
4. `docs/ARCHITECTURE.md` §1.1 and `README.md` §Repository layout keep naming two tool-config files, because the
   removed file was never in either statement, so the layout rule names the whole root set after the removal.
5. `backlog.md` keeps no copy of either closed finding, and `to-do.md` names neither file as a piece file; the open
   process-debt finding it keeps is the pending shape row recorded at `docs/WATCHED_RULES.md` §23.
6. No pin is added, renamed, or changed, so the pin count, the test module count, the fixture names, and every test
   claim in a document stay as measured before the piece, and
   `tests/test_layout.py::test_the_indexes_name_every_document_under_them` is unchanged.
7. Plain wording (`docs/WRITING_RULES.md` rule 6), no test count in a document (rule 2, check 5), no restated table
   row (rule 1, check 7), every test-name claim names a name the module defines (rule 3, check 1), no architectural
   or tactile metaphor, no marketing voice, no emoji, and no historical record in the markdown (rule 7).
8. No committed golden byte moves: `tests/golden` holds no data file, only 87 `.tf` files, and the committed set is
   compared with the working set through `git show`. The gate runs single-threaded in one process with no parallel
   plugin, the measurements run in `/tmp/opencode`, no measurement file is committed, and no test reads a network.

### Measurement, 2026-11-29

Run in `/tmp/opencode`, single-threaded, offline, on the tree that holds this work. The gate: `ruff check .`,
`ruff format --check .`, `python3 tools/check_documents.py`, and `python3 -m pytest -p no:cacheprovider`, recorded
as one measurement in `agent-status.md`.

The golden set, read through `git show` against the working set: 87 committed `.tf` files and no data file, sha256
over the committed contents `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708`, equal to the digest
of the working set, and no file name or content differs between the two, so the piece moves no printed byte, because
no pin reads a tool-config file.

The gate, measured 2026-11-29 single-threaded in one process with no parallel plugin, on the tree that holds this
work: `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 115
files, `python3 tools/check_documents.py` reports no finding in 10.27 s, and `python3 -m pytest -p no:cacheprovider`
exits 0 with 1,905 passed and the same 4 `tflint` skips, so 1,909 pins in 55 test modules, in 272.76 s. No count
moved against the measurement of the piece before this one, because no pin was added, renamed, or changed. Run times
on this machine move between runs, so each figure here is one measurement, and `tflint` is absent here, which is why
the 4 skips are the skips.
