# Agent Status

## Work-id pass, 2026-12-18 — complete

### The rule

`DRAFT.md` rule 13 keeps a work id in the planning files and the commit message, and out of code comments, help
text, and anything the binary prints. The pass `backlog.md` named ran repo-wide: every comment, docstring,
fixture comment, response header, workflow comment, and emitted string that carried a work id now names the rule
or the owner document that states it instead.

### What changed (commit `e08386f`)

- `src/` and `tests/`: the mechanical passes removed 2,204 id tokens from 132 files; the 224 lines they could
  not take were rewritten by hand, and the stranded punctuation the line joins left was rejoined. The emitted
  strings that carried an id lost it: the credential `description`, the property-scan report line, and the
  shadow-coverage sanity note.
- `tests/golden/`: the four cases were regenerated from the tool, so the set equals the bytes a run writes. 52
  files changed and every diff is the id and nothing else.
- `tests/responses/`: the harness marker reads `offline harness` without the id in the 11 response bytes, and
  the three pins that read it read the marker. The backlog entry's claim that no pin reads a work id was stale:
  four pins read one, and the source-fetch refusal pin now reads the rule's wording instead.
- `tools/`, `tests/fixtures/`, `.github/`: the same rewrite, including the CI workflow's version comment.
- Test function names keep the id in underscore form (`test_..._the_f3_9_scope_rule`): `docs/WRITING_RULES.md`
  rule 5 allows a feature id written as a name, and rule 13's forbidden list is comments, help text, and binary
  output. `acceptance.md` criterion 1 states the exception.
- One line keeps its id by design: `src/panorama_to_terraform.py` prints `Monitor Phase 1 and Phase 2
  negotiations` — IKE terminology in the operator's checklist, not a planning reference.

### The gate

The full suite passes with no failure and no new skip, with `TF_PLUGIN_CACHE_DIR` set and the Terraform and
tflint binaries on the PATH, so the four tflint pins run. `ruff check` and `ruff format --check` are clean over
122 files, and `tools/check_documents.py` reports every document agrees with measurement. Every Python file
parses.

### Where the work sits

The work is on the `workid-pass` branch in the `Panorama2Terraform-workid` worktree, unmerged: commit `e08386f`
carries the pass, commit `32d33e8` resolves the backlog entry. The review merges the branch, and the worktree
and branch are removed after the merge.