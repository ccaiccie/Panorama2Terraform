# Gate and CI

This document is the owner of the gate and CI rules. `docs/README.md` names it, and `README.md`, the root
index, names it too. `agent-status.md` keeps the status, the links and the measurements it recorded, and it
states no rule of its own.

Each rule here names the test that pins it. A rule with no pin is stated as a rule a person follows when they
run the commands, or as the CI step that enforces it, and that is recorded as such. This document states no test
count; the count lives in `agent-status.md` and the git history (`docs/WRITING_RULES.md` rule 2).

Three rule sets are outside this document and are not restated here:

| Rule | Owner |
|---|---|
| The layout, the flat test rule, `tests/conftest.py` as the one shared helper file and the one place the path to each test set is built, and the rule that the full run is the default gate | `docs/ARCHITECTURE.md` §1.1 |
| The writing rules, including the rule that a wording check lives in `tools/check_documents.py`, which the test set does not read | `docs/WRITING_RULES.md` rule 4 |
| The post-run gate on the output a run wrote, the two checks it gates by a flag, and the NOT RUN answer when the call asked for neither | `docs/ARCHITECTURE.md` §4.6 |

## Gate size

1. No smaller default gate is adopted. The full run `docs/ARCHITECTURE.md` §1.1 states is the default gate,
   and nothing is taken out of it.
2. A smaller run is a working loop on one area, as an explicit command-line selection. The full run runs after
   it, before a result is recorded or the work is committed.
3. A working loop is not a mark or a skip, for the reason `docs/ARCHITECTURE.md` §1.1 states. The suite states
   no marks, and `tests/conftest.py` states none, so a smaller set cannot become the default.
4. The plan check pins and the corpus pins stay inside the full run, because they carry the tool's promises and
   they are the slowest pins. `docs/ARCHITECTURE.md` §1.1 owns that reason, so this document keeps the decision.
5. The document review is not part of the test set or of the gate, so a recorded gate measurement names it as its
   own run and keeps a document-review result separate from a pin result (`tools/README.md`). It also runs as its own
   step in CI, in the job named below, so the separation holds on the CI line as well: what the step reports is a
   document-review result, and never a pin result. The rule that a wording check is not a pin is owned by
   `docs/WRITING_RULES.md` rule 4, so this rule names only which run reads the documents and how its result is
   recorded.
6. No pin holds the gate size, because a pin holds code and a name, not how a person runs the commands. The pin
   that holds this document's place in the index is
   `tests/test_layout.py::test_the_indexes_name_every_document_under_them`.
7. The project holds no hook config, so no file marks a smaller run as the default and no file denies a gate
   command. A hook config runs a subset and writes files, because a ruff hook runs with `--fix`, so it cannot be the
   run rule 1 states, and no file pins the hook tool itself, so no file owns a hook's version. The whole tree reads
   as already formatted, so no format pass is outstanding that a hook could hold out of the gate. No pin reads a hook
   config, so this is a rule a person follows when they run the commands, and it is recorded as such.

## The shared test definitions

The rule that `tests/conftest.py` is the one shared helper file, that a fact more than one test module reads is
stated once there, and that no test module imports another test module is owned by `docs/ARCHITECTURE.md` §1.1.
This section names the two resource-line patterns and the rule each serves. No test module defines a pattern of
its own.

1. `tests/conftest.py::RESOURCE_RE` answers the resource type for the pins that read the emitted type set. The
   set is read through `tests/conftest.py::emitted_types` over the committed goldens, and the pin that reads it is
   `tests/test_resource_mapping.py::test_emitted_types_match_goldens`.
2. `tests/conftest.py::RESOURCE_ADDRESS_RE` answers the same line with the local name captured, for the pins that
   read `findall` as pairs: `tests/test_dependency_wiring.py::test_local_names_are_sanitized_name_plus_digest` and
   `tests/test_dependency_wiring.py::test_vpn_references_and_brown_field_fallback`. A pattern with one capture
   group cannot serve a pin that reads pairs, so the two patterns stay two.
3. Both patterns require the block brace, so neither pattern is broader than the other, and no pin passes because
   a merged pattern is wider. The measurement that settled this is recorded in `backlog.md`. No pin holds the
   patterns as data: the pins read them as data from `tests/conftest.py`.

## The Python floor and the CI legs

1. `pyproject.toml` is the owner of the Python floor, and the CI legs read the floor through it. The floor is the
   pin `pyproject.toml` holds, 3.10, and `target-version` equals the floor, so the lint gate enforces the spelling
   the project writes.
2. The CI legs are the four minor versions `.github/workflows/python-tests.yml` names, 3.10, 3.11, 3.12 and 3.13.
   Each is a minor version and never an exact patch, because a runner image has no hosted build for an exact patch.
   The workflow names the legs and states no floor of its own, so no leg runs a Python below the floor the lint
   gate enforces.
3. The spelling the gate enforces at the floor is one spelling: `X | None` for an optional value, the callable rule
   read from `collections.abc`, and `strict` stated at every `zip` call. The pins that read the `collections.abc`
   spelling are `tests/test_reference_edges.py::test_the_module_resolves_no_name_and_records_no_name` and
   `tests/test_source_fetch.py::test_source_fetch_imports_are_standard_library`.
4. No pin reads `pyproject.toml` or the workflow file, so a floor or a leg moves by hand. `README.md` and
   `docs/USAGE_GUIDE.md` state the same value as the run requirement, and the owner they read it through is
   `pyproject.toml`, so the wording they state and the level the gate enforces cannot move apart.

## The document-review step

1. The document review runs in CI as its own step, in the `document-review` job of
   `.github/workflows/python-tests.yml`, on `python-version: '3.12'`, one of the four leg values the workflow
   already names, so the workflow states no Python level beyond the legs, and the job runs at or above the floor
   `pyproject.toml` owns.
2. The step reports by exit code: the script prints one line per finding and exits 1 when it prints any, so a
   document rule that disagrees fails that step. The script writes no file and calls no network, and the job installs
   no package, because the script reads only the standard library, so the step reads no `requirements.txt` entry and
   no package pin.
3. The job checks out with `fetch-depth: 0`, because check 3 reads `git blame`, `git ls-tree`, `git show` and
   `git log` at the commit `docs/LICENSING.md` names, and the default depth of `actions/checkout@v4` is 1, which
   holds only the tip commit. At depth 1 the commit the document names is not in the checkout, so check 3 measures
   nothing for it and reports findings: a shallow checkout breaks that check. The other six checks read files, so the
   depth does not change what they read. The measurement is recorded in `agent-status.md`, and no other job needs the
   full history.
4. No pin reads the workflow file, so the job, its step, and its checkout depth move by hand, which is the rule
   "The Python floor and the CI legs" rule 4 states for a floor and a leg. No pin is added for the step, because a
   pin reads a module or a test, and the document review is the script `docs/WRITING_RULES.md` rule 4 places outside
   the test set.

## The pins that run an external command

1. A pin that runs `tflint` or `terraform` skips only for a missing binary, and it asserts on a non-zero run. With
   the binary present, a failed run is a finding and not a skip, so a missing provider cache or an unreachable
   registry reads as a failure.
2. The `terraform-gate` CI job is where these pins run, because that job has both binaries. The matrix job runs the
   same set on runners with no binary, where the pins skip.
3. The test set resolves each binary in one place, `tests/conftest.py::TERRAFORM` and `tests/conftest.py::TFLINT`,
   so no pin resolves a binary a second time and the skip rule stays one rule.
4. `tests/conftest.py::provider_schemas` is the owner of the skip rule for the pins that read the provider schema
   through it. It skips only when no `terraform` binary is present, and a failed `terraform init` is a failure.
5. The two skip pins clear `PATH`, so they measure the same answer on a machine that has the binary, and they run
   in every CI job:
   `tests/test_sanity_gate.py::test_validate_without_the_binary_is_skipped_not_failed` and
   `tests/test_sanity_gate.py::test_tflint_without_the_binary_is_skipped_not_failed`.
6. A pin that reads which directory one of the two checks ran on passes no binary, so it runs on a machine that has
   neither and reads the directory from the result:
   `tests/test_write_path.py::test_the_plan_check_runs_on_one_directory_per_unit`. The pins that read a non-zero run
   through a binary are
   `tests/test_sanity_gate.py::test_a_non_zero_tflint_run_with_nothing_to_report_is_a_fail_finding` and
   `tests/test_sanity_gate.py::test_terraform_check_failure_is_a_fail_finding`.

## The tool pins and their owners

Each tool pin has one owner, and a document names the owner it reads the value through. A document states a version
only as the pin itself, or as the measurement it made.

| Pin | Owner | The test reads it through |
|---|---|---|
| The Terraform minimum | `src/commit_actions.py::TERRAFORM_MINIMUM` | `tests/conftest.py::declared_terraform_minimum` |
| The provider version | `tests/conftest.py::declared_provider`, read from the golden `provider.tf` | `tests/conftest.py::provider_schemas` |
| The CI Terraform version | the `terraform-gate` job of `.github/workflows/python-tests.yml` | no pin reads the workflow |
| The tflint version | the same job, and the committed answer measured on it, `tests/tflint/probe.json` | no pin reads the workflow |
| The two package pins, `pytest` and `ruff` | `requirements.txt` | no pin reads the file |

1. The pins that read the Terraform minimum read it through its owner and state no copy of it:
   `tests/test_commit_actions.py::test_the_generated_terraform_block_declares_the_minimum`,
   `tests/test_commit_actions.py::test_the_generated_readme_names_the_file_and_the_minimum`, and
   `tests/test_commit_actions.py::test_the_action_file_header_states_the_minimum_through_its_owner`. The committed
   goldens carry the same value, so a change to the minimum is a golden change.
2. The provider version has its owner in the test set, and `src/` reads nothing under `tests/`, so the print site
   in `src/panorama_to_terraform.py` states the version as a literal. `backlog.md` records that the one-owner rule
   holds in the test set for this pin, and that the fan-out is accepted.
3. A recorded measurement names the binary that answered it. The machine measurement names the binary on the
   machine, and a measurement taken on the CI line names the CI version, so the two lines are not read as one
   number. A gate number measured on the CI line needs a binary held outside the repository, which `backlog.md`
   records.
4. The two package pins have no pin that reads them, so they move by hand, and no reader is added for them. Their
   reader is the CI install step, which is not a pin, and a pin that read a tool-config file would be the pattern
   `pyproject.toml` and the workflow file already avoid. The file holds no tool pin, so no Terraform or provider
   entry is added to it: each of the four pins above has one owner, and an entry here would state a version outside
   its owner. `docs/COVERAGE_MATRIX.md` is the only document that states the two package values, and it names the
   file it reads them through, which is the shape this section's rule allows. A pin move is a gate change, so the
   answer that moves with it names the binary that answered it. Taken 2026-12-02: the lint pin moves to 0.17.6, and
   the one finding that version reported on this tree is fixed in the same commit, at
   `tests/test_state_coverage.py:690`, the nested `if` inside the `elif` in the mapping scan. Measured on this tree
   with the 0.17.6 binary run from outside the repository, because the binary on this machine answers 0.16.10: after
   the fix both versions report nothing, and the format gate reports every file it reads already formatted. The test
   pin stays at 9.1.1: measured 2026-11-23 and again 2026-12-02, 9.1.1 and 9.2.0 give the same run on the same tree,
   so a move there changes no code and is not taken.
5. `pre-commit` is pinned in no file, so a hook config has no version owner and cannot be project tooling. The
   tool-config files the layout states are `pyproject.toml` and `requirements.txt`, named by the root index and by
   `docs/ARCHITECTURE.md` §1.1, so a third tool-config file could not enter the layout without changing that rule.
6. A pin sweep reads the tracked set. Each pin in the table above reads its value through the owner that table names,
   and every owner in it is a tracked file, so a sweep that counts the files carrying a pin value counts the files git
   tracks. This rule has no pin, because a pin reads a module or a test and a sweep is a measurement a person runs, so
   the set is stated here and read by the person who runs the sweep. `docs/ARCHITECTURE.md` §1.1 owns the rule that no
   run output is committed, so an ignored run output directory in the working tree is local material and no rule reads
   the strings inside it: a sweep that reads the whole tree can report a file that no pin and no document-review check
   reads. A run output directory is not read by a sweep, so a stale one in the working tree is a local cleanup and not
   a gate finding. The counts this rule rests on, and the count difference an ignored file makes, are recorded in
   `agent-status.md`. The set this rule states does not change what `tools/check_documents.py` check 3 reads, because
   that check reads the tracked files at the commit `docs/LICENSING.md` names.

## What this document does not cover

The shape-table and write-path rules are outside this document. Their owner is `docs/WATCHED_RULES.md`, the index of
those rules, which names this document as the owner of the gate and CI rules, so neither document keeps a watch list
of its own. The writing rules are owned by `docs/WRITING_RULES.md`, and the layout rule, the flat test rule and the
rule that the full run is the default gate are owned by `docs/ARCHITECTURE.md` §1.1.
