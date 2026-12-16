# To Do

Open work only. Completed epic, phase, feature and task records are removed here, so the git history and the owner
documents hold them. Rule wording lives at its owner document, named by `docs/README.md`, so this file holds no rule
of its own. Facts that need a live target are in `backlog.md`. The acceptance criteria for the current task are in
`acceptance.md`.

## Current feature, Epic 14 piece 14E, the virtual-wire object

The feature planned 2026-12-16, in the `virtual-wire-object` worktree, is this file's current feature. The plan
is in `acceptance.md`: the run emits one `panos_virtual_wire` resource per `network/virtual-wire/entry` entry,
carrying the seven attributes the pinned schema declares, and the 14D unit print is untouched. Its pieces are
14E.1, which lands the object in one commit — the fixture, the container row, the parse method, the emitter,
the mapping rows, the golden and the moves the object forces; 14E.2, which writes the four pins in
`tests/test_virtual_wire.py` and names the module in the README index; and 14E.3, which rewrites the stale
decision text in `docs/RESOURCE_MAPPING.md` and `docs/COVERAGE_MATRIX.md`, closes the `backlog.md` gap entry
and records the gate. The criteria for every piece are in `acceptance.md`.

## Decisions that need a choice rather than a measurement, and stay open

The error-code data table, which no piece has read, so a code value inside a committed response file stays one
instance read from that file (`docs/API_DOCUMENTATION_AND_MOCKS.md` §5, `backlog.md`). The four decisions that need a
choice rather than a measurement: the `value` key printed under four names, the `description` key `parse_tags` does
not fill, the order a merged site record needs, and whether a merged ownership set holds one row per entry identity
or one per entry identity per source. Each of them needs a decision before a piece can be written, and the piece
that needs one today is 14B.2, blocked on the F3.5 rulebase value and on a source that states the position a live
rulebase holds.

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

- **14E** — the virtual-wire object, planned 2026-12-16: the run emits `panos_virtual_wire` for
  `network/virtual-wire/entry` entries, carrying the seven attributes the pinned schema declares — `name`,
  `location`, `interface1`, `interface2`, `tag_allowed`, `link_state_pass_through { enable }` and
  `multicast_firewalling { enable }`. The plan, the fixture shape and the measured print bytes are in
  `acceptance.md`, so the piece is written from taken readings: one commit for the object and the moves it
  forces, one for the pins, one for the documents and the record. The unit tag value and the level a live
  target writes for a unit stay open facts in `backlog.md`, so the piece emits only what the pinned schema
  declares.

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
