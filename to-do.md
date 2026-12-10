# To Do

Open work only. Completed epic, phase, feature and task records are removed here, so the git history and the owner
documents hold them. Rule wording lives at its owner document, named by `docs/README.md`, so this file holds no rule
of its own. Facts that need a live target are in `backlog.md`. The acceptance criteria for the current task are in
`acceptance.md`.

## Current feature, Epic 14 piece 14D, the virtual-wire emit decision

The feature planned 2026-12-09, in the `virtual-wire-emit` worktree, is this file's current feature. The decision
is taken in `acceptance.md`: the run keeps printing a virtual-wire unit as `panos_ethernet_interface` with a
`virtual_wire` block and emits no `panos_virtual_wire` for it. Its pieces are 14D.1, which records the decision at
`docs/COVERAGE_MATRIX.md` §Testing methodology and `docs/RESOURCE_MAPPING.md`; 14D.2, which states it in the read
and print comments and the fixture header; 14D.3, which pins it against the run's block set and the pinned
provider schema; 14D.4, which closes the entry in `backlog.md` and this file and names what the decision leaves
open; and 14D.5, the gate measurement and the status record. No piece changes a print, a container row, a golden
byte or a corpus gap count. The criteria for every piece are in `acceptance.md`.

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

- **14E** — the virtual-wire object, drafted 2026-12-10 and not yet a piece: a run that emits
  `panos_virtual_wire` for `devices/entry/vsys/entry/network/virtual-wire/entry`. Today no parse method reads that
  container, so a wire entry lands in the ledger as `unaccounted`, is named by the console `Entry Coverage` section
  and by `MANUAL_SETUP_REPORT.txt` §Entry Coverage: Containers The Parser Does Not Read, reaches no `.tf` file, data
  file or import row, and is not counted by the sanity gate, because no check reads container coverage. The piece
  takes the seven attributes the pinned schema declares — `name`, `location`, `interface1`, `interface2`,
  `tag_allowed`, `link_state_pass_through { enable }` and `multicast_firewalling { enable }` — the container row at
  `network/virtual-wire` in `src/container_coverage.py`, a parse method for the container, the `EMITTED_TYPES`,
  `LOCATION_SCHEMA` and `COVERAGE_MATRIX.md` rows, the writer, the golden files and the pins. The fixture half is
  measured: a scratch export that models one wire beside two virtual-wire-mode ethernet entries and one layer-3
  parent runs exit 0 and names the wire twice in `CONVERSION_REPORT.txt` as `unaccounted`. Its criteria still need
  writing in `acceptance.md`. The unit tag value and the level a live target writes for a unit stay open facts in
  `backlog.md`, so the piece emits only what the pinned schema declares.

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
