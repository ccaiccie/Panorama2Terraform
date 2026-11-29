# Acceptance criteria

This file carries the record for the current task. Completed piece records live in the git history. The epic
records stay as pointers: Epic 13's rules are in `docs/INPUT_SHAPES.md`, and Epic 14's criteria are not restated
here because that epic still has open pieces in `to-do.md` and its decisions are in `docs/IMPORT_BINDING.md` §2.

## Piece, the set a pin sweep reads, and the stale run output in the root
(the current task, main, 2026-11-29; the `backlog.md` entry "Ignored run output in the root still carries the old
pin strings", read at `docs/GATE_AND_CI.md` "The tool pins and their owners", the owner of the tool-pin rules, with
the layout half read through `docs/ARCHITECTURE.md` §1.1)

### The decision

A pin sweep reads the tracked set, and the stale run output in the root is cleared as a local action. Five facts,
each read from the code or measured on this tree.

1. **A pin reads a pin value through its owner, and every owner is a tracked file.**
   `tests/conftest.py::declared_provider` reads the provider version from a committed golden `provider.tf`, and
   `tests/conftest.py::provider_schemas` reads it through that helper. `tests/conftest.py::declared_terraform_minimum`
   reads `src/commit_actions.py::TERRAFORM_MINIMUM`. The CI Terraform version and the tflint version are read from the
   workflow job and from the committed answer `tests/tflint/probe.json`. No pin reads the root working tree for a pin
   value, so the set a sweep counts is the set the owners sit in, which is the set git tracks.
2. **The layout rule puts run output outside every rule the tool states.** `docs/ARCHITECTURE.md` §1.1 states that
   `examples/` holds the sample input and the example text files only, and that no run output is committed. So an
   ignored directory in the working tree holds local material, not project material, and no rule reads the strings
   inside it.
3. **The two reads of the tree are not the same set, so the sweep set has to be stated.** The document review reads a
   fixed set of directories, so an ignored markdown file enters no check that reads documents. Check 3 reads the
   tracked files at the commit `docs/LICENSING.md` names. The pin that holds the index rule,
   `tests/test_layout.py::test_the_indexes_name_every_document_under_them`, reads markdown names through
   `REPO_ROOT.rglob("*.md")`, so an ignored markdown file enters the set it reads. A count that reads the whole tree
   can report a file no rule reads, so a sweep reads the tracked set.
4. **"Clear the tree" is a rule and an action.** As a rule: a run output directory in the working tree is not read by
   a sweep, and a stale one is a local cleanup, not a gate finding. As an action: `terraform_example/` is removed from
   the working tree, after `git check-ignore` confirms it is ignored and `git ls-files` confirms nothing under it is
   tracked. `panorama_cache/` is fetched customer data, which `.gitignore` names as such, so it is left in place.
   A gitignored file is not part of a commit, so the commit holds the document changes and the removal is reported as
   a local action.
5. **The decision needs no new pin and no new check.** `docs/WRITING_RULES.md` rule 4 says a pin measures content or
   a name and never document wording, and rule 2 says no test count lives in a document, so the set a sweep reads is
   stated at its owner and read by a person when they run a sweep.

### The evidence, read from the code and the tree before the piece

Measured 2026-11-29 on the tree at `9f25a55`, in `/tmp/opencode`:

- A sweep over the tracked set, text files only, for the current pin values (2.0.15 and `>= 1.16`) answers 39 files.
  The whole-tree read answers the same 39, so an ignored file gains nothing for the current pin values: the ignored
  run output carries the pre-Piece-12A.2 strings, not the current ones.
- A sweep over the same two sets for the old pin strings (2.0.14 and `>= 1.14`) answers 45 tracked files and 6
  ignored files, so the whole-tree read is 51 and the difference an ignored file makes is 6. The 6 are all under
  `terraform_example/`: the two `provider.tf` files, the `actions.tf` file, the two `.terraform.lock.hcl` files, and
  the generated `README.md`. The 2026-11-23 entry recorded 49 files or 44; the tree has moved since that measurement.
- Eight markdown documents state a pin value: `README.md`, `agent-status.md`, `backlog.md`, `docs/ARCHITECTURE.md`,
  `docs/CODEBASE_ASSEMBLY.md`, `docs/COVERAGE_MATRIX.md`, `docs/RESOURCE_MAPPING.md`, `docs/USAGE_GUIDE.md`. The
  files that carry the value as the pin itself are the 24 `.tf` files: the 17 golden `provider.tf` files, the 6 golden
  `actions.tf` files, and `tests/tflint/probe.tf`; the value is also stated at the owners `src/commit_actions.py`,
  the `terraform-gate` workflow job, and `requirements.txt`.
- `tests/test_layout.py::test_the_indexes_name_every_document_under_them` reads 32 tracked markdown documents and 5
  ignored markdown files, so the pin that holds the index rule reads the whole tree, not the tracked set. The 5
  ignored files answer no finding, because each is named `README.md` and the root index names that name, so the read
  is a name read and not a document under an index.
- `terraform_example/` holds 28 files: run output for two unit directories plus the report and record files at the
  root, and the `terraform` provider cache inside `.terraform/`. `panorama_cache/` holds 5 cached API responses, two
  of which answer the same names as committed responses in `tests/responses/` and three of which are additional
  fetched entries. Nothing under either directory is tracked, and `git check-ignore` answers `.gitignore` line 36 for
  `terraform_example/` and line 39 for `panorama_cache/`.
- `ruff check .` is clean at `py310` with the 120-character line length, and `ruff format --check .` answers 115
  files already formatted. `python3 tools/check_documents.py` reports no finding.
- The test set holds 1,233 test functions in 55 modules, which answer as 1,905 passed with the same 4 `tflint` skips
  on this machine, where `tflint` is absent, so 1,909 pins.
- `tests/golden` holds 87 `.tf` files and no data file, and the sha256 over the committed contents read through
  `git show` is `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708`, equal to the digest of the
  working set.

### Criteria

1. The decision is recorded at `docs/GATE_AND_CI.md` "The tool pins and their owners", the owner that states the
   pin-fan-out rule: which set a pin sweep reads, why that set is the tracked set, and the fact that the rule has no
   pin, so the sweep set is read by a person. It links to `docs/ARCHITECTURE.md` §1.1 for the fact that no run output
   is committed, and states no layout rule of its own. `docs/README.md` and the root index already name that owner, so
   neither gains a name.
2. `docs/ARCHITECTURE.md` §1.1 keeps the layout half of the decision: an ignored directory in the working tree holds
   local run output, not project material, and no index names a file inside it. The phrase check 4 requires in §1.1,
   that the test set is named by the root index, stays in the same paragraph.
3. `tools/README.md` states which set the document-review checks read, so a reader can see that an ignored file is not
   one of the documents the checks read, and names the owner that states the sweep set.
4. No pin is added, renamed or changed, and no check counts files: the existing pattern holds this fact because a pin
   reads its owner and a document states the set a person reads. `docs/WRITING_RULES.md` rules 2 and 4 are unchanged,
   and `tests/test_layout.py::test_the_indexes_name_every_document_under_them` is unchanged. No index gains a name.
5. The stated set does not change what check 3 reads: check 3 reads the license counts, the notice count and the
   `src/` module count at commit `ac7609e` through `git ls-tree`, `git show`, `git blame` and `git log`, so removing an
   ignored directory moves no part of that check.
6. `backlog.md` keeps no copy of the closed finding; `to-do.md` never named this item as a piece file and is
   unchanged; `README.md` is unchanged, because it states no rule about what a sweep reads.
7. The removal is verified before it is made: `git check-ignore` answers an ignore rule for both directories, and
   `git ls-files` answers nothing tracked under `terraform_example/`. The commit holds the document changes, and the
   removal is recorded in `acceptance.md` and `agent-status.md` as a local action. `panorama_cache/` is left in place.
8. Plain wording (`docs/WRITING_RULES.md` rule 6), no test count in a document (rule 2, check 5), no restated table
   row (rule 1, check 7), every test-name claim names a name the module defines (rule 3, check 1), no architectural or
   tactile metaphor, no marketing voice, no emoji, and no historical record in the markdown (rule 7), with completed
   detail removed from the tracking markdown (rule 9, owned by `AGENTS.md`).
9. No committed golden byte moves: `tests/golden` holds no data file, only 87 `.tf` files, and the committed set is
   compared with the working set through `git show`. The gate runs single-threaded in one process with no parallel
   plugin, the measurements run in `/tmp/opencode`, no measurement file is committed, and no test reads a network.

### Measurement, 2026-11-29

Run in `/tmp/opencode`, single-threaded, offline, on the tree that holds this work. The gate: `ruff check .`,
`ruff format --check .`, `python3 tools/check_documents.py`, and `python3 -m pytest -p no:cacheprovider`, recorded
as one measurement in `agent-status.md`.

The sweep measurement, before the piece, text files only:

| Set read | Current pin values (2.0.15, `>= 1.16`) | Old pin strings (2.0.14, `>= 1.14`) |
|---|---|---|
| tracked files | 39 | 45 |
| ignored files | 0 | 6 |
| whole tree | 39 | 51 |

The pinned value owners sit in tracked files, so a sweep that reads the tracked set and a sweep that reads the whole
tree answer the same number for the current pin values, and answer 45 against 51 for the strings the ignored run
output still carries.

The index rule read, before the piece: 32 tracked markdown documents and 5 ignored markdown files, so the pin reads
the whole tree. Every ignored file answers `README.md` and the root index names that name, so the pin answers no
finding. `tools/check_documents.py` reads a fixed set of directories, so none of the ignored markdown files is read
by check 1, check 5, check 6 or check 7.

What was removed from the working tree, after the verification: `terraform_example/`, 28 files, 2 of them unit
directories with `.tf` files, the provider cache under `.terraform/`, the two `.terraform.lock.hcl` files, the
generated `README.md`, the report files and the record files. Nothing under it was tracked. What was left:
`panorama_cache/`, 5 cached API responses, which `.gitignore` names as fetched customer data. The stale strings the
removed files carried were 2.0.14 and `>= 1.14` in the two `provider.tf` files, in `actions.tf`, in the two
`.terraform.lock.hcl` files, and in the generated `README.md`.

The golden set, read through `git show` against the working set: 87 committed `.tf` files and no data file, sha256
over the committed contents `e07a27537de83bdd5e31b89d76e2e315c38f19e7e7b985620f8645abf23bb708`, equal to the digest
of the working set, and no file name or content differs between the two, so the piece moves no printed byte, because
no pin reads a document for the set a sweep reads.

The gate, measured 2026-11-29 single-threaded in one process with no parallel plugin, on the tree that holds this
work: `ruff check .` clean at `py310` with the 120-character line length, `ruff format --check .` clean on 115 files,
`python3 tools/check_documents.py` reports no finding, and `python3 -m pytest -p no:cacheprovider` exits 0 with 1,905
passed and the same 4 `tflint` skips, so 1,909 pins in 55 test modules. No test file changed, so no pin was added,
renamed or changed, and no count moved against the measurement of the piece before this one. Run times on this machine
move between runs, so each figure here is one measurement, and `tflint` is absent here, which is why the 4 skips are
the skips.
