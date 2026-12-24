# To Do

Open work only. Completed epic, phase, feature and task records are removed here, so the git history and the owner
documents hold them. Rule wording lives at its owner document, named by `docs/README.md`, so this file holds no rule
of its own. Facts that need a live target are in `backlog.md`. The acceptance criteria for the current task are in
`acceptance.md`.

## Epic 14 — the blocks a run binds to the live config (design record `docs/IMPORT_BINDING.md`)

Planned in the `import-pairing` worktree, 2026-11-23, and merged into main at `9fe33c7`. The decisions are in
`docs/IMPORT_BINDING.md` §2, the criteria are in `acceptance.md`, and the live facts are in `backlog.md`. Decisions
1, 2, 3, 4, 5, 6, 8 and 9 are taken; decision 7 is untaken, so no piece can be written from it. No `src/` file is
touched until a piece lands, and a branch that still holds work is joined by hand against main. Each piece names the
decision it reads, so no piece can be written from an untaken decision.

The open piece:

- **14B.2** — the rule types: the shape decision in §2 decision 7, then the instance half of
  `import_blocks.IMPORT_ROW_FIELDS` if the shape changes. The F3.5 rulebase value no longer blocks it: that
  gate closed offline 2026-12-23 at the provider source, with the `position` shape and the import id shape
  (`backlog.md`, the rulebase entry). The decision itself is now writable offline; what stays live is the
  ordered name list a live rulebase holds, which the bound entries read (`backlog.md`, Epic 14 fact 3).

## Feature-sized items that stay blocked

Feature-sized items that stay blocked on a fact the tool cannot read offline are recorded in `backlog.md` and are not
pieces here: the ordered name list a live rulebase holds (F3.5's remaining half), which gates the import block for a
rule entry — the rule data column for `rulebase` no longer waits on a live fact, because an export names a rule's
rulebase by nesting and the accepted value strings closed offline 2026-12-23 (`backlog.md`, the rulebase entry);
a config entry inside a stack needs a provider location
shape; the EDL `certificate_profile` field needs a rule that makes the EDL site resolve names; the per-entry report
`profile_name` column needs a value the provider does not declare; and the path 2 live facts in
`docs/API_CONVERSION_PATH.md` §4 need a live target.
