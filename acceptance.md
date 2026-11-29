# Acceptance criteria

This file carries the record for the current task. Completed piece records live in the git history. The epic
records stay as pointers: Epic 13's rules are in `docs/INPUT_SHAPES.md`, and Epic 14's criteria are not restated
here because that epic still has open pieces in `to-do.md` and its decisions are in `docs/IMPORT_BINDING.md` §2.

## Piece, the document review as a CI step
(the current task, main, 2026-11-29; the `backlog.md` entry "The document rules are enforced outside the gate",
read at `docs/GATE_AND_CI.md`, the owner of the gate and CI rules)

### The decision

The document review becomes a CI step. Four facts, each read from the code or measured on this tree.

1. **The gate already holds tool runs that are not pins.** `AGENTS.md` names the gate as `ruff check .`,
   `ruff format --check .` and `pytest`, and `docs/ARCHITECTURE.md` §1.1 states the same three commands. The lint
   run and the format run enforce rules by reading the tree and exiting non-zero, and no pin holds either of them.
   A document-review step has the same shape: it reads the tree, it exits 1 when it prints a finding, and it is not
   a pin, because `docs/WRITING_RULES.md` rule 4 owns the rule that a pin measures content or a name and never
   document wording. So the writing rules that `tools/check_documents.py` reads — the claim rule, the matrix parity,
   the no-test-count rule and the once-naming rule — can be enforced by a CI step without any of them becoming a pin.
2. **The step costs one run.** The script reads only the standard library, writes no file, calls no network, and
   answers no finding in 9.64 s on this tree, measured 2026-11-29. One CI step is enough, and it needs no installed
   package, so it reads no `requirements.txt` entry.
3. **It needs a checkout with the full history.** Check 3 reads `git blame`, `git ls-tree`, `git show` and `git log`
   at the commit `docs/LICENSING.md` names, `ac7609e`. `actions/checkout@v4` fetches only the tip commit, so a
   shallow checkout holds no commit for that check to read. Measured 2026-11-29 in `/tmp/opencode`: a depth-1 clone
   answers 28 findings, all from check 3, and exits 1; a full clone answers no finding in 6.35 s. So the CI step
   needs `fetch-depth: 0`, and no other job needs it, because checks 1, 2, 4, 5, 6 and 7 read files only.
4. **The step moves by hand.** `docs/GATE_AND_CI.md` "The Python floor and the CI legs" rule 4 states that no pin
   reads `pyproject.toml` or the workflow file, so the job, its step and its checkout depth are changed by a person,
   not by a pin. No pin is added for the step, and no test reads the workflow file, so the pin count and the test
   module count do not move.

The gate definition does not change: the gate is the three commands `AGENTS.md` names, and the document review is
not part of the test set, so a recorded gate measurement still names it as its own run and keeps its result separate
from a pin result. What changes is that a finding is reported in CI as well as in a person's run.

The job that runs it: `document-review`, on one leg value the workflow already names, with no install step, and
reporting by exit code — one line per finding, exit 1 on any finding.

### The evidence, read from the code before the piece

Measured 2026-11-29 on the tree at `9e3a26a`:

- `ruff check .` is clean at `py310` with the 120-character line length, and `ruff format --check .` answers 115
  files already formatted.
- `python3 tools/check_documents.py` reports no finding in 9.64 s and exits 0.
- The script states in its own docstring that it is a document review, that the test set does not read it, and that
  it imports no tool module; it imports `ast`, `re`, `subprocess`, `sys` and `pathlib` and writes no file.
- Check 3 is the only check that reads git: `blame_by_author` runs `git blame --line-porcelain` at the commit, and
  `content_at` runs `git show`; `check_licensing` also runs `git ls-tree` and `git log`. Checks 1, 2, 4, 5, 6 and 7
  read files, so they answer the same in a shallow checkout.
- No pin reads the workflow file. The only test-set place that names it is a comment in `tests/conftest.py`, and the
  only pins that name the script are in a comment, not in a measurement: `tests/test_layout.py` states the index
  rule, and `tests/test_api_requests.py` states that the wording check lives in `tools/check_documents.py`.
- `docs/GATE_AND_CI.md` names `docs/WRITING_RULES.md` rule 4 as the owner of the rule that a wording check lives in
  the script, which the test set does not read, so that rule is not restated here.
- The test set holds 1,233 test functions in 55 modules, which answer as 1,905 passed with the same 4 `tflint` skips
  on this machine, where `tflint` is absent, so 1,909 pins.
- `tests/golden` holds 87 `.tf` files and no data file, and the sha256 over the committed contents read through
  `git show` is `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708`, equal to the digest of the
  working set.

### Criteria

1. The decision is recorded at `docs/GATE_AND_CI.md`, the owner of the gate and CI rules: the job that runs the
   document review, how it reports, the checkout condition that check 3 needs, and the fact that the step moves by
   hand because no pin reads the workflow file. Gate size rule 5 states the new position, and the rule that a wording
   check is not a pin stays with `docs/WRITING_RULES.md` rule 4, so this piece states no writing rule.
2. `tools/README.md` changes in the same commit, because it states today that the script is not part of the gate and
   that a wording edit is not a CI failure. It names the CI step and the checkout condition, and points at the owner.
3. `docs/README.md` names the document review in the row that describes `docs/GATE_AND_CI.md`, because the root index
   names every document under it and the index row lists what the owner states. `README.md` is unchanged, because its
   statement that the document-wording checks are not pins stays true, and it states no CI rule of its own.
   `docs/WRITING_RULES.md` rule 4 is unchanged.
4. No pin is added, renamed or changed, and no test reads the workflow file, so the pin count, the test module count
   and every test-name claim in a document stay as measured before the piece, and
   `tests/test_layout.py::test_the_indexes_name_every_document_under_them` is unchanged. No index gains a name.
5. `backlog.md` keeps no copy of the closed finding; `to-do.md` is unchanged, because it never named this item as a
   piece file and keeps only the open process-debt item, the pending shape row recorded at `docs/WATCHED_RULES.md` §23.
6. Plain wording (`docs/WRITING_RULES.md` rule 6), no test count in a document (rule 2, check 5), no restated table
   row (rule 1, check 7), every test-name claim names a name the module defines (rule 3, check 1), no architectural
   or tactile metaphor, no marketing voice, no emoji, and no historical record in the markdown (rule 7).
7. No committed golden byte moves: `tests/golden` holds no data file, only 87 `.tf` files, and the committed set is
   compared with the working set through `git show`. The gate runs single-threaded in one process with no parallel
   plugin, the measurements run in `/tmp/opencode`, no measurement file is committed, and no test reads a network.

### Measurement, 2026-11-29

Run in `/tmp/opencode`, single-threaded, offline, on the tree that holds this work. The gate: `ruff check .`,
`ruff format --check .`, `python3 tools/check_documents.py`, and `python3 -m pytest -p no:cacheprovider`, recorded
as one measurement in `agent-status.md`.

The checkout measurement. A depth-1 clone, which is what `actions/checkout@v4` gives by default, answers 28 findings
in 4.43 s and exits 1, all of them from check 3, because the commit `docs/LICENSING.md` names is not in the checkout
and the check measures nothing for it. A full clone, `fetch-depth: 0`, answers no finding in 6.35 s. So the CI step
needs `fetch-depth: 0`, and the checks that read files only are not affected by the depth.

The golden set, read through `git show` against the working set: 87 committed `.tf` files and no data file, sha256
over the committed contents `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708`, equal to the digest
of the working set, and no file name or content differs between the two, so the piece moves no printed byte, because
no pin reads a workflow file or a tool-config file.

The gate, measured 2026-11-29 single-threaded in one process with no parallel plugin, on the tree that holds this
work: `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 115
files, `python3 tools/check_documents.py` reports no finding in 19.93 s, and `python3 -m pytest -p no:cacheprovider`
exits 0 with 1,905 passed and the same 4 `tflint` skips, so 1,909 pins in 55 test modules, in 505.80 s. No count
moved against the measurement of the piece before this one, because no test file changed: no pin was added, renamed
or changed. Run times on this machine move between runs, so each figure here is one measurement, and `tflint` is
absent here, which is why the 4 skips are the skips.
