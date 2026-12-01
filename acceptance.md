# Acceptance criteria

This file carries the record for the current task. Completed piece records live in the git history. The epic
records stay as pointers: Epic 13's rules are in `docs/INPUT_SHAPES.md`, and Epic 14's criteria are not restated
here because that epic still has open pieces in `to-do.md` and its decisions are in `docs/IMPORT_BINDING.md` §2.

## Epic 15 — the six security profile bodies (closed 2026-11-30; the measurement below is the record)

The six profile containers are the largest area the pinned provider can model and the converter prints nothing
for: the run writes a comment that names each profile and the resource name the emitter would have used. The
provider declares a resource for every one of them, so the gap is not a provider gap; it is the parse and the
print. This piece takes the shape-table rule already in `docs/ARCHITECTURE.md` §4.9 and applies it to the six
containers, so the table is the only shape owner, the parse reads through it, the emitter prints from it, and the
gate rule reads the same rows.

### The measurements this piece rests on

Taken 2026-11-30 on the pinned provider (`PaloAltoNetworks/panos ~> 2.0.15`, read with
`terraform providers schema -json` in `/tmp/opencode/schemacheck`), and on this tree:

1. **The levels the table has to state.** 43 rows and 196 fields for the six types, `location` left out
   because it is the placement fact and not a field a row declares. A row stands under every level the walk
   enters, and no row stands under a `block` field, because a `block` field is not in `SHAPE_LEVELS`. The per
   type counts, rows then fields: antivirus 6/22, anti-spyware 17/68, vulnerability 10/49, url-filtering
   6/39, file-blocking 2/9, wildfire-analysis 2/9. The measurement that stated 78 levels counted the empty
   alternatives as levels; those are `block` fields and hold no row.
2. **The choice rows, measured with `terraform validate`.** Six rows state a choice the provider reads as
   exactly one: `rules/action` for anti-spyware and for vulnerability, `threat_exception/action` for both,
   `botnet_domains/lists/action` for anti-spyware, and `credential_enforcement/mode` for url-filtering. The
   re-measurement of 2026-11-30 ran 78 calls in `/tmp/opencode/measure_choice.py` against provider 2.0.15 in
   `/tmp/opencode/schemacheck2`, Terraform 1.16.2: each row refuses more than one of its alternatives and also
   refuses none, and only a row that states no choice accepts none. A block that states two of the alternatives
   is refused with `Invalid Attribute Combination` naming the list. No
   other profile level is a choice: `botnet_domains/rtype_action` states three independent strings, and
   `botnet_domains/sinkhole` and `threat_exception/time_attribute` state fields that are not alternatives.
   `sensitive` is empty for every row, because no profile field is marked sensitive, so `VALUE_VARIABLES` gains
   no row.
3. **The field-name rule covers every profile field with no exception.** Each profile field name becomes the
   input element name through `ShapeTable.xml_name` (`_` becomes `-`): `machine_learning_models` is
   `machine-learning-models`, `ml_action` is `ml-action`, `wfrt_hold_mode` is `wfrt-hold-mode`,
   `inline_exception_edl_url` is `inline-exception-edl-url`. So `PROFILE_SHAPE` needs no exception map, and
   the parse reaches every field through the one rule.
4. **The text rule this piece adds.** A profile entry states its choice as the element's text, not as the
   element under the level: the export writes `<action>default</action>`, where the filter and protocol tables
   read the choice as the tag of the child element. So the choice reader answers the element's text when the
   element has text, and the tag when it does not, and the alternative's value is what its shape word states:
   the text for a leaf word, the empty object for `block`. This is the one change to the shape reading rules,
   and no protocol, filter or certificate row is affected, because none of them has a level with text.
5. **The two network containers stay out.** `network/virtual-wire` and `network/vlan` answer `unaccounted`
   (`docs/ARCHITECTURE.md` §3.1), and the provider declares `panos_virtual_wire` and `panos_vlan`. They are not
   this piece, because `panos_virtual_wire` states `interface1` and `interface2` while the export holds one
   `interface` member list, and `tag_allowed` comes from the `Allowed` attribute of the `tag` element, so both
   need a rule that reads a value from a place a row cannot name. They stay in `backlog.md`.
6. **The `inventory` kind empties, decided 2026-11-30.** The six profile containers are the only rows that use
   the `inventory` destination kind, and the only output that kind prints is the profile comment. When the six
   rows become `emitted`, no row uses the kind and no module prints it, so the kind is removed from
   `container_coverage.DESTINATION_KINDS` and the seven-kind pins and the shape lists move with it. The profile
   comment output goes with it: the block is the record for each profile.

### Criteria

1. `PROFILE_SHAPE` is data read as data. No pin states a profile row or a profile row shape; the pins read the
   rows through `PROFILE_TABLE` and hold each row, field and shape word against the live provider schema, and
   `selects` is held as the choice the provider reads as exactly one, measured with `terraform validate`.
2. The parse reads the six containers through the table and states no field name of its own, so
   `tests/test_protocol_object.py::test_the_table_is_the_only_shape_owner` holds for the fourth table. Each
   entry is the object the ledger marks and carries the five scope facts, and an entry with no name is skipped.
   An entry the table cannot state is marked with the reason the choice rule answers, so the report names it.
3. The emitter prints one block per entry from the table, in the row's order, with `location` from the placement
   rule, and the block validates against the pinned provider for every row the table states.
4. The gate rule `profile_blocks` reads the same rows through the same block reader and field reader as the
   three existing shape rules, is in `CHECK_ORDER`, and reports no finding on the corpus run.
5. The property scan measures the six rows: every field a row declares is read by the emitter, and the corpus
   run reports no property finding for a profile entry. The field gaps the scan cannot measure stay grounded by
   the table pins, because an entry inside an entry is not in the scan scope.
6. The six `CONTAINER_TABLE` rows are `emitted` and name the resource type, the six `COVERAGE_MATRIX` rows name
   the fixture entry and the file, `EMITTED_TYPES` and `LOCATION_SCHEMA` gain one row per type, and the resource
   name each block carries is reached through the naming rule with the device-group context the location prints,
   which moves the profile digests in the goldens.
7. `inventory` is not a destination kind, and the pins and documents that named the eight kinds state seven.
8. The gate runs clean: `ruff check .`, `ruff format --check .`, `python3 tools/check_documents.py`, and
   `python3 -m pytest -p no:cacheprovider` single-threaded, with `terraform validate` clean on the profile
   blocks the run writes.
