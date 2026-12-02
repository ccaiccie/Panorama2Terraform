# Acceptance criteria

This file carries the record for the current task. Completed piece records live in the git history. The epic
records stay as pointers: Epic 13's rules are in `docs/INPUT_SHAPES.md`, and Epic 14's criteria are not restated
here because that epic still has open pieces in `to-do.md` and its decisions are in `docs/IMPORT_BINDING.md` §2.

## The seventh security profile container, zone protection (piece F16.1)

Zone protection is the security profile category `PROFILE_SHAPE` states no row for, so its entries reach the report
with name and description only. The pinned provider declares `panos_zone_protection_profile` for it, so the gap is
the parse and the print, not the provider. This piece applies the shape-table rule `docs/ARCHITECTURE.md` §4.12
states for the six containers to the seventh one, so the table is the only shape owner for it as well: the parse
reads through the table, the emitter prints from it, and the gate rule reads the same rows. The container comment
output disappears, because the block is the record for the entry.

### The decisions this piece takes

1. **The entry-row path.** A row is keyed by the element chain the parse reads, which is the chain the export holds
   for the container. The six hang under `PROFILE_TABLE.root` (`profiles`), because that is the group the export holds
   them in, and the seventh hangs at the top level: the export holds a zone protection entry as
   `zone-protection-profile/entry`, outside the `profiles` group, so the entry row is `zone-protection-profile` and
   `root` names the group for six rows and the entry itself for the seventh. pango states the same container as
   `network/profiles/zoneprotection`, so the row key and the pango path name one container read two ways; the profile
   table states no path of its own, so the pin compares the row key with the `CONTAINER_TABLE` path. The fixture keeps
   the element name `zone-protection-profile`, so the path the pin reads for the entry row and the element the fixture
   holds are the same fact.
2. **The placement.** The provider declares `ngfw`, `template` and `template_stack` for
   `panos_zone_protection_profile` and no `device_group` or `shared` sub-block, which is the same set pango's
   `zoneprotection` `Location` states, and pango's `Location.IsValid` accepts no shared placement. So a shared entry
   reaches no location sub-block the type declares, and `location_data` answers the template placeholder for it. The
   fixture entry that prints a block is placed in a template, so the block carries a location the provider declares
   for the type, and the shared entry stays as the record of what the run prints for a placement the type cannot
   carry.
3. **The choice rows, measured with `terraform validate`.** A level is a row with `selects` only when the provider
   reads it as exactly one attribute: the measurement refuses more than one alternative and also refuses none. The
   first run wrote `location = { shared = {} }`, which this type refuses, so its answers were taken again with
   `location.ngfw` on provider 2.0.15 with Terraform 1.16.2, measured 2026-12-01, each alternative written as its
   smallest value. Measured that way, four rows answer, so four rows state `selects`: `flood/tcp_syn` (`red`,
   `syn_cookies`), `net_inspection` (`predefined_rule`, `rule`), `scan/action` (the four action words), and
   `scan_white_list` (`ipv4`, `ipv6`). `net_inspection` is grounded on the reading that writes none, because writing
   one of its alternatives answers the provider's own path fault; `scan_white_list` answers both readings only after
   its none reading is written as a member entry, because a set cannot be written as an empty object. No other zone
   protection level answers the pair: `and_condition/operator`, which the first run read as a choice, answers only
   `Invalid Path Expression for Schema` on both readings, so it keeps `selects` empty, and every level under it answers
   the same fault or does not answer inside the limit. A row whose choice is part of its value keeps the level word,
   which is decision 5.

4. **The pair is measured with each alternative written as its smallest value.** A reading that writes every field of
   a level at full size credits that level with an error that belongs to a level under it: writing all of `flood`
   writes `flood/tcp_syn` in the same resource, whose own pair fires there, so `flood` read as a choice row. The
   reading that answers the rule writes each alternative as an empty object, so only the rule of the level the row
   states can fire, and the answer is credited to the level the error names. Measured this way on provider 2.0.15 with
   Terraform 1.16.2 on 2026-12-01, `flood` accepts the reading with none, which is what the provider source says: the
   source writes every group on the alternatives themselves, so a level with no group of its own answers nothing when
   it is written empty, and `flood` carries none.
5. **`selects` can name part of a row's fields.** Two zone protection rows state a field beside their alternatives:
   `flood/tcp_syn` states `enable` with `red` and `syn_cookies`, and `scan_white_list` states `name` with `ipv4` and
   `ipv6`. The choice is the whole value only for a row whose fields are all alternatives, which is the fact the
   container pins hold for the six containers; for these two rows the shape word stays the level word, `object` and
   `string_list`, and `selects` names the pair, which is the reading `PROTOCOL_SHAPE` already holds for
   `protocol/ospfv3/auth_profile`. `sanity_checks._shape_choice_findings` reads both readings, so the gate needs no
   new rule.
6. **Four fields the measurement cannot read.** The source writes the `mask` and `prefix` pair as a string validator
   on four fields of `equal_to/context`: `ip_source_address`, `ip_destination_address`, `ip6_source_address` and
   `ip6_destination_address`. Inside a `[` entry `terraform validate` answers `Invalid Path Expression for Schema` for
   any block that writes one of them, so the pair cannot be measured at those four fields and no block the run writes
   can validate for them. The row keeps them as fields, which is what the provider declares, and states no choice
   there because the measurement cannot answer one; the fixture holds no content for them, and the
   `terraform validate` check covers the rows that do not carry them.
7. **Levels the pair cannot be read at.** `terraform validate` answers only its own path fault,
   `Invalid Path Expression for Schema`, for both readings of the `context` levels under `operator`, including the
   reading that writes none of the four fields that carry the string validator, and most of them do not answer inside
   90 s at all, so the choice rule has no measured answer there and those rows keep `selects` empty. A longer limit
   answers `operator` itself as the path fault on both readings, which is the same answer, so it keeps none as well.
   The source says the provider groups the fields of each of those levels as exactly one, which `backlog.md` holds as
   the fact a pin cannot hold through the measured reading. A block that prints one alternative at a level that
   answers the path fault validates, so the fixture content for those levels states one alternative each.

### Criteria

1. `PROFILE_SHAPE` holds one entry row for zone protection and a row for every level the walk enters under it, and
   every field and shape word of those rows is a fact the pinned provider declares. `selects` is held as the choice
   the provider reads as exactly one, measured with `terraform validate` as criterion 3 states, and `sensitive` is
   empty for every row because no zone protection field is marked sensitive, so `VALUE_VARIABLES` gains no row.
2. No pin states a zone protection row or a row shape: the pins read the rows through `PROFILE_TABLE` and hold each
   row, field, shape word and choice against the live provider schema, in the same shape the six container pins have.
3. The parse reads the seventh container through the table and states no field name of its own, so
   `tests/test_protocol_object.py::test_the_table_is_the_only_shape_owner` holds for the seventh path. Each entry is
   the object the ledger marks and carries the five scope facts, and an entry with no name is skipped. An entry whose
   choice the table cannot state carries the reason the mapping cannot name a value for it and prints no block.
4. The emitter prints one block per entry from the table, in the row's order, with `location` from the placement
   rule, and the block validates against the pinned provider for every row the table states, except the four fields
   decision 6 names.
5. The gate rule `check_profile_blocks` reports no finding on the corpus run with the seventh path in the table, and
   the choice rule reads the four rows that state `selects` at the level or entry the walk enters, including the two
   rows where the choice is part of the value.
6. The property scan measures the seventh row: every field it declares is read by the emitter, and the corpus run
   reports no property finding for a zone protection entry.
7. The `CONTAINER_TABLE` row for zone protection becomes an `emitted` row whose note names the provider type, so the
   comment output for the category disappears; `EMITTED_TYPES` and `LOCATION_SCHEMA` gain one row, `COVERAGE_MATRIX`
   gains the entry row, and the pins that read the profile print site read seven paths. The report pins that named
   zone protection as name-and-description only move with the row.
8. The fixture content for the levels the table states, the goldens for one real run, and the documents that name the
   seventh category move together: `docs/ARCHITECTURE.md` §4.12, `docs/COVERAGE_MATRIX.md` §1,
   `docs/RESOURCE_MAPPING.md`, `README.md`, and `docs/WATCHED_RULES.md` §13.
9. The gate runs clean: `ruff check .`, `ruff format --check .`, `python3 tools/check_documents.py`, and
   `python3 -m pytest -p no:cacheprovider` single-threaded, with `terraform validate` clean on the blocks the run
   writes.
