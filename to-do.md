# To Do

Open work only. Completed epic, phase, feature and task records are removed here, so the git history and the owner
documents hold them. Rule wording lives at its owner document, named by `docs/README.md`, so this file holds no rule
of its own. Facts that need a live target are in `backlog.md`. The acceptance criteria for the current task are in
`acceptance.md`.

## The pieces the decisions of 2026-12-16 unlock

The five decisions that needed a choice rather than a measurement are taken: the error-code data
table is declined, the address `value` key takes the set-of-names row, the tag row drops the `description`
key the parse never fills, the merged site record takes the directory order rule, and the merged ownership
set holds one row per entry identity. Three of the five unlock a piece; the address `value` piece landed
2026-12-16, so the two pieces below stay open. Each piece takes its acceptance criteria in `acceptance.md`
before code, following the project rule.

- The tag row: `description` leaves the `panos_administrative_tag` row's properties, and the emitter's fallback
  read leaves with it in the same change, which the matrix's maintenance duty requires.
- The site record's order: `site_data` states the order rule for a row it reads back — the join field,
  `directory` — and `codebase_state.JOIN_KEYS` names it for the site record. No byte changes on the committed
  corpus.

The error-code decision and the ownership decision name no piece: the refusal keeps the code-0-only
acceptance, and the merge already holds one row per entry identity.

## Epic 14 — the blocks a run binds to the live config (design record `docs/IMPORT_BINDING.md`)

Planned in the `import-pairing` worktree, 2026-11-23, and merged into main at `9fe33c7`. The decisions are in
`docs/IMPORT_BINDING.md` §2, the criteria are in `acceptance.md`, and the live facts are in `backlog.md`. Decisions
1, 2, 3, 4, 5, 6, 8 and 9 are taken; decision 7 is untaken, so no piece can be written from it. No `src/` file is
touched until a piece lands, and a branch that still holds work is joined by hand against main. Each piece names the
decision it reads, so no piece can be written from an untaken decision.

The open piece:

- **14B.2** — the rule types: the shape decision in §2 decision 7, then the instance half of
  `import_blocks.IMPORT_ROW_FIELDS` if the shape changes. Blocked on the F3.5 rulebase value and on a source that
  states the position a live rulebase holds, so it stays out of the pieces until both land.

## Feature-sized items that stay blocked

Feature-sized items that stay blocked on a fact the tool cannot read offline are recorded in `backlog.md` and are not
pieces here: the rulebase value string and the rule position from a live target (F3.5), which also gate the rule data
column for `rulebase` and the import block for a rule entry; a config entry inside a stack needs a provider location
shape; the EDL `certificate_profile` field needs a rule that makes the EDL site resolve names; the per-entry report
`profile_name` column needs a value the provider does not declare; and the path 2 live facts in
`docs/API_CONVERSION_PATH.md` §4 need a live target.
