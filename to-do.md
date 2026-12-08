# To Do

Open work only. Completed epic, phase, feature and task records are removed here, so the git history and the owner
documents hold them. Rule wording lives at its owner document, named by `docs/README.md`, so this file holds no rule
of its own. Facts that need a live target are in `backlog.md`. The acceptance criteria for the current task are in
`acceptance.md`.

## Current feature, the tracking markdown and the documents brought up to date

The pass taken 2026-12-04, in the `tracking-cleanup` worktree, is this file's current feature. Its pieces were the
completed records removed from this file and `PLAN.md`, the closed entries cleared from `backlog.md`, and the wordings
the tree contradicted corrected in the documents, the `src/resource_mapping.py` header comment, two code comments and
one test docstring. No rule and no test behaviour changed, so no golden byte moved and no pin moved. Its record is in
`agent-status.md`. The pass closed Epic 18, whose product pieces landed before it: the table, the read, the print, the
fixture, the goldens, the gate rule, and the pins that read its findings; the pieces that completed it were the gate
measurement and the tracking markdown. Epic 18 holds no open piece, so the open work is what follows.

## Decisions that need a choice rather than a measurement, and stay open

The error-code data table, which no piece has read, so a code value inside a committed response file stays one
instance read from that file (`docs/API_DOCUMENTATION_AND_MOCKS.md` §5, `backlog.md`). The four decisions that need a
choice rather than a measurement: the `value` key printed under four names, the `description` key `parse_tags` does
not fill, the order a merged site record needs, and whether a merged ownership set holds one row per entry identity
or one per entry identity per source. Each of them needs a decision before a piece can be written, and the two pieces
that need a decision are 14B.2, blocked on the F3.5 rulebase value and on a source that states the position a live
rulebase holds, and 14D, the virtual-wire choice.

## Epic 14 — the blocks a run binds to the live config (design record `docs/IMPORT_BINDING.md`)

Planned in the `import-pairing` worktree, 2026-11-23, and merged into main at `9fe33c7`. The decisions are in
`docs/IMPORT_BINDING.md` §2, the criteria are in `acceptance.md`, and the live facts are in `backlog.md`. Decisions
1, 2, 3, 4, 5, 6, 8 and 9 are taken; decision 7 is untaken, so no piece can be written from it. No `src/` file is
touched until a piece lands, and a branch that still holds work is joined by hand against main. Each piece names the
decision it reads, so no piece can be written from an untaken decision.

The open pieces:

- **14B.2** — the rule types: the shape decision in §2 decision 7, then the instance half of
  `import_blocks.IMPORT_ROW_FIELDS` if the shape changes. Blocked on the F3.5 rulebase value and on a source that
  states the position a live rulebase holds, so it stays out of the pieces until both land.
- **14D** — whether the run should emit `panos_virtual_wire` for a virtual-wire unit. The choice moves the
  `nested-block` container row, the print, and the goldens, so it stays in `backlog.md` and no code has changed.

## Feature-sized items that stay blocked

Feature-sized items that stay blocked on a fact the tool cannot read offline are recorded in `backlog.md` and are not
pieces here: the rulebase value string and the rule position from a live target (F3.5), which also gate the rule data
column for `rulebase` and the import block for a rule entry; a config entry inside a stack needs a provider location
shape; the EDL `certificate_profile` field needs a rule that makes the EDL site resolve names; the per-entry report
`profile_name` column needs a value the provider does not declare; the path 2 live facts in
`docs/API_CONVERSION_PATH.md` §4 need a live target; and the two shapes the F5.6 comparison table cannot state as one
name need a fixture that exercises them, because the table's content is read from a measurement over the committed
corpus rather than from a name; the tag half also needs the parse to fill the `description` key its row declares,
which `parse_tags` does not read.
