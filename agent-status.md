# Agent Status

## Research pass, 2026-12-23 — complete

### What was asked and done

The `workid-pass` branch was reviewed file by file (192 files; an AST diff proved 62 of the 85 Python
files changed only in docstrings, and every `src/` and `tests/` code change is prose-only), five
leftover work ids were removed on the branch, and the branch was merged into main at `16efc1a`. The
gate ran on the merged tree: the full suite passes with exit 0 (2,066 tests, no failures, no skips —
the four tflint pins ran), `ruff check` and `ruff format --check` are clean, and
`tools/check_documents.py` reports every document agrees with measurement. The worktree and branch
were removed after the merge.

Then the offline research pass, with no live target (the user's instruction: offline only):

- **F3.5, the rulebase value string** — closed offline by reading the provider source at the pinned
  release (the checkout at tag `v2.0.15` of `terraform-provider-panos`, and the pango module its
  `go.mod` pins). Both `rulebase` fields are free strings defaulting to `pre-rulebase`; the accepted
  path elements are the pango constants `pre-rulebase` and `post-rulebase` (`rulebase` only for a
  `shared` location); the 2.0.14 binary-literal reading is superseded. Recorded at `backlog.md`
  (the rulebase entry), with follow-through in `docs/API_CONVERSION_PATH.md` §4,
  `docs/API_DOCUMENTATION_AND_MOCKS.md` §(the fact table), and the decision 7 gate wording in
  `docs/IMPORT_BINDING.md` §2, `PLAN.md`, and `to-do.md`.
- **The two rule shapes** — the resource `panos_security_policy_rules` requires a `position` object
  (`where` in `first|last|before|after`, `pivot`, `directly`): a movement instruction, not an ordinal,
  so the live position fact answers as pivot names. And the import id of the four rule types is the
  base64 JSON object naming location, position, and the full entry-name set — an import row for a
  rule type states the whole member set. Recorded at `docs/IMPORT_BINDING.md` §2 decision 7 and
  `backlog.md` Epic 14 fact 3. `docs/ARCHITECTURE.md` already stated the id shape correctly.
- **Epic 13 facts 1–3** — answered from the Palo Alto Networks administration documentation: the
  snapshot export writes one XML file and the config bundle is an archive holding a configuration per
  device, so the archive member rule is reached in the ordinary case for bundles; no documentation or
  committed export shows a `DOCTYPE` (all 73 export fixtures start at the `<?xml` prolog; only the
  two hostile fixtures carry the string). Recorded at `backlog.md` (the Epic 13 open-facts entry)
  and `docs/INPUT_SHAPES.md` §5. Fact 4 (a committed sample bundle) stays open.

### Where the work sits

All of it is committed on main. Nothing is pushed yet: main is ahead of `origin/main` and seven stale
origin branches (`backup`, `dev`, `development`, `history-rewrite`, `licensing`, `new-lic`,
`phase2-rewrite`) wait to be deleted, both approved by the user.

### Next open work

- Decision 7 (`docs/IMPORT_BINDING.md` §2) is now decidable offline; its facts are recorded. Piece
  14B.2 follows the decision.
- The rest of Epic 13 and 14 live-target facts stay in `backlog.md`.
