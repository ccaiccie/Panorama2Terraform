# Acceptance — Epic 14D: the run prints no `panos_virtual_wire` block

Current task: the decision pass planned 2026-12-09 in the `virtual-wire-emit` worktree. This file holds the
decision and the criteria the pieces must satisfy. The planning pass wrote only this file and the current-feature
section of `to-do.md`: it changed no `src/` file, no test, no fixture, and no golden, and merged nothing.

## The decision

Taken 2026-12-09, without a live target. **The run keeps printing a virtual-wire unit as
`panos_ethernet_interface` with a `virtual_wire` block, and the run does not emit `panos_virtual_wire` for it.**
The `nested-block` container row stays, the print stays, every golden byte stays, and the open choice closes at
its owner document, `docs/COVERAGE_MATRIX.md`, and at the two documents that point at it, `docs/RESOURCE_MAPPING.md`
and `backlog.md`.

The readings the decision rests on, each measured 2026-12-09:

1. **The type names a different object.** `panos_virtual_wire` declares `name`, `location`, `interface1`,
   `interface2`, `tag_allowed`, `link_state_pass_through { enable }` and `multicast_firewalling { enable }`, and
   nothing else. Measured with `terraform providers schema -json` on Terraform v1.16.2 at `/usr/bin/terraform`
   against `PaloAltoNetworks/panos ~> 2.0.15`: 128 resources and 128 data sources, and `panos_virtual_wire` is
   one of each. The provider's own mapping writes it at `network/virtual-wire/entry/<name>`: the pango module
   that `go.mod` names states the suffix `network`, `virtual-wire`, `$name` at `network/virtualwire/entry.go:18`.
   That path is the object the PAN-OS admin guide lists under Network > Virtual Wires: a name, two Ethernet
   interfaces, Tag Allowed, Multicast Firewalling, Link State Pass Through. The guide states a virtual wire
   subinterface as a numeric suffix (1-9,999) of the interface it is configured on, with its own Comment, Tag
   (VLAN tag 0-4,094), Netflow Profile, IP Classifier, Virtual Wire, Virtual System and Security Zone settings.
   A unit is a level of an interface; a virtual wire is a pair of interfaces.
2. **The unit's stated values have no attribute to go into.** The pinned schema declares no `tag`, `comment`,
   `parent`, `ip` or mode attribute on `panos_virtual_wire`. `tag_allowed` is not the unit's `<tag>`: the same
   guide page states that a virtual wire subinterface must use a tag that is not in the parent's Tag Allowed
   list, and the PAN-OS Python SDK writes a virtual wire's `tag` value to the path `tag-allowed`. A block for
   that type cannot print the unit's `comment`, which the run prints today, and cannot print its tag value.
3. **No declared type states the unit.** Of the 128 resource names and 128 data-source names, the only name
   holding `wire` is `panos_virtual_wire`, no name holds `tap`, and the only unit types are
   `panos_ethernet_layer3_subinterface` and `panos_aggregate_layer3_subinterface`. The provider's mapping holds
   the virtual-wire mode as a block inside the ethernet entry: `virtualWireXml` reads `lacp`, `lldp` and
   `netflow-profile`, and `tapXml` reads `netflow-profile` (`network/interface/ethernet/entry.go:1349-1360`).
   The module writes those two types at `network/interface/ethernet/subinterface/layer3/entry.go:18`
   (`network/interface/ethernet/$parent/layer3/units/$name`) and
   `network/interface/aggregate/subinterface/layer3/entry.go:18`
   (`network/interface/aggregate-ethernet/$parent/layer3/units/$name`), and those are the packages
   `internal/provider/ethernet_layer3_subinterface.go` and `internal/provider/aggregate_layer3_subinterface.go`
   import. `network/subinterface/ethernet/layer3` states the same ethernet suffix and no provider file imports it.
   Nothing in the pinned provider reads a `virtual-wire/units` level.
4. **The provider's own example splits the two shapes.** `docs/resources/virtual_wire.md` at `v2.0.15` shows two
   `panos_ethernet_interface` blocks with `virtual_wire = {}` and one `panos_virtual_wire` block that names them
   through `interface1` and `interface2`. The run's print is the interface half. No fixture under
   `tests/fixtures/` and no file under `examples/` holds a virtual wires entry at `network/virtual-wire/entry`,
   so no run can state the virtual-wire half today.

Two other shapes were measured and refused:

- Print the unit as `panos_ethernet_layer3_subinterface`, which would reach the unit's `parent` and `tag`
  attributes. Refused: the provider writes that type at `network/interface/ethernet/<parent>/layer3/units/<name>`
  (`network/subinterface/ethernet/layer3/entry.go:18`), a level a virtual-wire unit does not sit at, so applying
  the output would create a layer-3 subinterface the export does not state.
- Print a `panos_virtual_wire` block named `ethernet1/4.1` with no `interface1` and no `interface2`. Refused:
  applying it would create a virtual wire object the export never states, with no member interfaces.

Reopening the choice is one deliberate change. It moves the container row's destination, `EMITTED_TYPES`,
`LOCATION_SCHEMA`, `COVERAGE_MATRIX`, the print, the golden set, the corpus gap table, the two pins 14D.3 writes,
and the three documents that state the choice, in the same commit.

## Design

### The provider facts the decision reads

| Fact | Measured value | Read at |
|---|---|---|
| `panos_virtual_wire` attributes | `name` (required), `location` (required), `interface1`, `interface2`, `tag_allowed`, `link_state_pass_through { enable }`, `multicast_firewalling { enable }` | `terraform providers schema -json`, Terraform v1.16.2, provider `~> 2.0.15` |
| `panos_virtual_wire` location sub-blocks | `ngfw`, `shared`, `template`, `template_stack`; none carries `vsys` | same schema read |
| XML path the provider writes | `network/virtual-wire/entry/<name>` | pango `network/virtualwire/entry.go:18` |
| ethernet mode blocks the provider reads | `<virtual-wire>` reads `lacp`, `lldp`, `netflow-profile`; `<tap>` reads `netflow-profile` | pango `network/interface/ethernet/entry.go:1349-1360` |
| unit types the provider declares | `panos_ethernet_layer3_subinterface`, `panos_aggregate_layer3_subinterface` | same schema read; the provider imports pango `network/interface/ethernet/subinterface/layer3` and `network/interface/aggregate/subinterface/layer3`, whose suffixes are `network/interface/ethernet/$parent/layer3/units/$name` and `network/interface/aggregate-ethernet/$parent/layer3/units/$name` |

### The container rows

The table `src/container_coverage.py` holds 110 rows and eight `nested-block` rows. The decision touches one of
them, by keeping it.

| Row (`method`, `path`, `destination`) | Level | What the decision does |
|---|---|---|
| `parse_interfaces`, `network/interface/ethernet`, `emitted` | section | unchanged: a `<mode>virtual-wire</mode>` or `<mode>tap</mode>` entry prints its mode block inside the `panos_ethernet_interface` block |
| `parse_interfaces`, `network/interface/virtual-wire/units`, `nested-block` | section | unchanged: the row keeps its destination and its note, so `entry_coverage.matrix_row_for` answers no matrix row and the entry joins no property-scan scope |
| `parse_interfaces`, `network/interface/tunnel/units`, `emitted` | section | unchanged: the note keeps the TAP nested block, because 0 of the 128 declared resource names hold `tap` |
| `parse_interfaces`, `ipv6/address`, `nested-block` | section | unchanged: the decision names no address row |
| `parse_interfaces`, `ip` and `layer3/ip`, `nested-block` | sub-shape | unchanged: the decision names no address row |

No row's `destination`, `note`, `level` or `read_via` field changes, so `entry_coverage.row_detail` prints the
same text for the unit entry in `CONVERSION_REPORT.txt`.

### The print shape, measured today

A run on `tests/fixtures/interfaces_ethernet.xml` prints these three blocks, shortened here to the lines the
decision keeps: the `location` block each block prints first is left out, and the `#` lines are this document's
note about the source entry, not printed output.

```hcl
resource "panos_ethernet_interface" "ethernet1_3_7cadbd2e" {
  name = "ethernet1/3"        # <mode>virtual-wire</mode> <virtual-wire><tag>100</tag></virtual-wire>
  virtual_wire = {}
}

resource "panos_ethernet_interface" "ethernet1_5_814411b1" {
  name = "ethernet1/5"        # <mode>tap</mode> <tap><tag>300</tag></tap>
  tap = {}
}

resource "panos_ethernet_interface" "ethernet1_4_1_9b5f9a0b" {
  name = "ethernet1/4.1"      # network/interface/virtual-wire/units/entry, <tag>200</tag>, <comment>
  comment = "Wire unit on ethernet1/4"
  virtual_wire = {}
}
```

`_emit_ethernet_interface` reads `tag` through the recorded object for every interface kind and prints a `tag`
line only for a type that declares the attribute, today the two `*_layer3_subinterface` types. So the tag value a
virtual-wire or TAP entry states reaches no printed line, and this decision keeps that fact recorded rather than
writing an attribute the pinned schema does not declare. The quote leaves out the `location` block each real block
prints first, and the local names carry the run's name hash.

### Report and gate behaviour, measured today

The run on `tests/fixtures/interfaces_ethernet.xml` writes 5 `.tf` files, 2 data files and 7 resources, prints
`Property entries inside config-object entries: 20 (property scan: 0 entries with a property no output read)`,
and reports `Sanity gate: PASS (0 FAIL, 2 WARN)` with exit code 0. The two WARN facts are the round-trip
cross-check reading 4 ledger entries against 5 `panos_ethernet_interface` blocks, and 0 ledger entries against 2
`panos_ethernet_layer3_subinterface` blocks. The unit entry's report line reads
`captured: comment, mode, tag, type  [vsys1]`. The corpus holds 19 round-trip findings on 8 fixtures, split
3 + 15 + 1 by category, and the interfaces fixture holds the one instance of the third category. Every number in
this paragraph stays the number the pass measures afterwards.

### What stays out

- `panos_virtual_wire` joins no table: `EMITTED_TYPES`, `LOCATION_SCHEMA` and `COVERAGE_MATRIX` keep 50 rows
  each, `NOT_EMITTED_TYPES` keeps 1 and `REPORT_ONLY_TYPES` keeps 4, and none of them names the type. Its row in
  `DATA_SOURCE_SCHEMA` stays, because `tests/test_data_source_schema.py::test_the_table_covers_every_data_source`
  holds that table against the 128 declared data sources.
- No new `.tf` file, `output_file` value, data block, import row or name rule. The run prints no new block, so the
  import row recorded at the block print site names no new object, and `import_blocks.rule_types`, which reads the
  four `*_policy_rules` types from the `rulebase` field `LOCATION_SCHEMA` declares, stays those four.
- No golden byte: the four golden cases read `examples/sample_panorama_config.xml`,
  `tests/fixtures/kitchen_sink.xml`, `tests/fixtures/address_objects.xml` and
  `tests/fixtures/filter_containers.xml`, and none of them holds a `virtual-wire` element, so the regeneration
  procedure in `tests/test_golden_files.py` is not run by any piece.

### What the other choice would have required

Recorded so the decision can be reopened against numbers, not against a preference:

- the row's `destination` moves to `emitted`, and `matrix_row_for` then names a matrix row, so the entry joins
  the property-scan scope and the row's `properties` list must name exactly the keys the emitter reads
  (`tests/test_coverage_matrix.py::test_declared_property_is_a_key_the_emitter_reads`);
- `EMITTED_TYPES`, `LOCATION_SCHEMA` and `COVERAGE_MATRIX` each gain a row, and
  `tests/test_resource_mapping.py::test_emitted_types_match_goldens` fails until a golden case states a
  virtual-wire unit, because that test compares the emitted set with the types the goldens hold;
- the unit's `comment` and tag values must be dropped, because the type declares neither attribute;
- the round-trip facts for the fixture move to 4 against 4 and 0 against 2, which moves the corpus table from 19
  facts to 18 and the category split from 3 + 15 + 1 to 3 + 15 + 0.

### What this decision does not settle

- The tag value a virtual-wire or TAP entry states, and the nesting a unit has under its interface, state no
  output, because no declared type names them. Recorded in `backlog.md`, owned by `docs/COVERAGE_MATRIX.md`
  §Testing methodology.
- The corpus holds no virtual wires entry at `network/virtual-wire/entry`, so the provider's virtual-wire object
  has no row, no parse method and no emitter. A piece that emits it needs a fixture that states that container with
  `interface1`, `interface2`, `tag-allowed`, `link-state-pass-through` and `multicast-firewalling`, all of which
  the guide page and the pinned schema state. Named in `backlog.md` and in `to-do.md`.
- `parse_interfaces` reaches the ethernet unit level as a direct child of the entry and the aggregate unit level
  through `layer3`, and reaches this container through one absolute pattern. The exact level a live Panorama
  export writes for a virtual-wire unit is a fact the tool cannot read offline. Recorded in `backlog.md` with the
  live-target facts.

## Pieces

Each piece reads the decision above. No piece is written from an untaken reading.

- **14D.1 — the decision is recorded at its owner documents.**
  Files: `docs/COVERAGE_MATRIX.md` §Testing methodology, which replaces the open-choice sentences with the
  decision and its measurements and names the four captured fields the nested-block pin measures, which of them
  reach a printed line (`comment`, `mode`) and which print nothing for this kind (`tag`); `docs/RESOURCE_MAPPING.md`,
  the `panos_ethernet_interface` row and the paragraph under `INTERFACE_RESOURCE_TYPES`. Pins written: none.
  Pins moved: none.
- **14D.2 — the read and the print comments state the decision.**
  Files: `src/panorama_to_terraform.py` (the unit loop comment and the mode comment in `_emit_ethernet_interface`),
  `src/resource_mapping.py` (the `EMITTED_TYPES` network comment), `tests/test_interfaces.py` (module docstring),
  `tests/fixtures/interfaces_ethernet.xml` (header comment; no element, attribute or entry name moves).
  Pins written: none. Pins moved: none. No table field changes, so no report byte and no golden byte moves.
- **14D.3 — the decision is pinned as behaviour and as schema data.**
  Files: `tests/test_interfaces.py`. Pins written: `test_the_virtual_wire_unit_prints_the_parent_interface_type`
  (the run on `tests/fixtures/interfaces_ethernet.xml` writes no `resource "panos_virtual_wire"` block in any
  `.tf` file, and prints `ethernet1/4.1` as the type `INTERFACE_RESOURCE_TYPES` names for the ethernet kind) and
  `test_the_pinned_schema_names_no_type_for_a_virtual_wire_unit` (the pinned schema holds no resource name for a
  virtual-wire unit, `panos_virtual_wire` declares none of `tag`, `comment` or `parent`, and its `location`
  declares no `vsys` sub-block). Both read the run's block set or the pinned schema through the session fixture
  in `tests/conftest.py`, and neither reads source text or document wording. Pins moved: none; the two pins that
  hold today's print, `tests/test_interfaces.py::test_virtual_wire_and_tap_emit_as_blocks` and
  `tests/test_property_coverage.py::test_the_nested_block_line_names_only_the_fields_the_emitter_reads`, stay as
  they are.
- **14D.4 — the tracking markdown closes the open choice and names what stays open.**
  Files: `backlog.md` (the `nested-block` entry keeps the destination-kind rule and drops the open-choice sentence;
  the three readings under What this decision does not settle become entries named at their owners), `to-do.md`
  (the Epic 14 open-piece list drops 14D, the open-decisions paragraph drops the virtual-wire choice, and the
  follow-up is named once), `agent-status.md`. Pins written: none.
- **14D.5 — the gate measurement and the status record.**
  Files: `agent-status.md`. Runs the four commands in criterion 14 and records the numbers there.

## Acceptance criteria

1. `docs/COVERAGE_MATRIX.md` §Testing methodology states the decision as a measurement, in the shape the rest of
   the documents use: the date, the Terraform binary version, the provider version, the attributes
   `panos_virtual_wire` declares, and the XML path the provider writes for it. It states no open choice for a
   virtual-wire unit, names no URL (the readings and their URLs stay in this file), and names the four captured
   fields
   `tests/test_property_coverage.py::test_the_nested_block_line_names_only_the_fields_the_emitter_reads` measures
   and says which of them reach a printed line.
2. `docs/RESOURCE_MAPPING.md` states the decision where it now calls the choice open, in the
   `panos_ethernet_interface` row and in the paragraph under `INTERFACE_RESOURCE_TYPES`.
3. No document, comment, docstring or fixture header calls the choice open. The command
   `grep -rni "virtual.wire" --include="*.md" --include="*.py" --include="*.xml" docs backlog.md to-do.md src tests examples | grep -i open`
   names 7 lines on this tree today — the two `docs/RESOURCE_MAPPING.md` lines, the `docs/COVERAGE_MATRIX.md` line,
   the `backlog.md` line, the two `src/` comments, and the `tests/test_interfaces.py` docstring line — and names no
   line after 14D.1, 14D.2 and 14D.4 land. The pass also rewrites the two sentences the command cannot pair on one
   line: the 14D entry in `to-do.md` and the header comment in `tests/fixtures/interfaces_ethernet.xml`.
4. `src/container_coverage.py` keeps its row for `network/interface/virtual-wire/units` with `destination`
   `nested-block` and its note unchanged, and
   `python3 -c "import sys; sys.path.insert(0,'src'); import container_coverage as cc; print(len(cc.CONTAINER_TABLE), sum(1 for r in cc.CONTAINER_TABLE if r.destination == 'nested-block'))"`
   prints `110 8`, the same as today.
5. The type joins no emitted table: `panos_virtual_wire` is absent from `EMITTED_TYPES`, `LOCATION_SCHEMA`,
   `COVERAGE_MATRIX`, `NOT_EMITTED_TYPES` and `REPORT_ONLY_TYPES`, present in `DATA_SOURCE_SCHEMA`, and the counts
   stay 50, 50, 50, 1 and 4.
6. A run on `tests/fixtures/interfaces_ethernet.xml` into `/tmp/opencode/vwprobe` writes the same bytes as the
   run measured 2026-12-09: 5 `.tf` files, 2 data files, 7 resources, `virtual_wire = {}` for `ethernet1/3` and
   for `ethernet1/4.1`, `tap = {}` for `ethernet1/5`, `comment = "Wire unit on ethernet1/4"` for the unit, and the
   string `panos_virtual_wire` appears in no file the run writes.
7. The same run reports `Sanity gate: PASS (0 FAIL, 2 WARN)`, `round_trip: WARN` with the two facts (4 against 5
   for `panos_ethernet_interface`, 0 against 2 for `panos_ethernet_layer3_subinterface`), the property line
   `20` and `0`, the unit line `captured: comment, mode, tag, type  [vsys1]`, and exit code 0.
8. `tests/test_round_trip.py::test_the_rule_reports_the_gaps_the_corpus_contains` passes against the unchanged
   `CORPUS_GAPS` table: 19 facts on 8 fixtures, split 3 + 15 + 1.
9. `tests/test_property_coverage.py::test_scan_scope_is_the_entries_a_matrix_row_covers` passes unchanged:
   `matrix_row_for` answers no row for the container path and the run reports no property finding.
10. The two pins 14D.3 writes exist in `tests/test_interfaces.py`, pass, and read a table or the pinned schema
    rather than a source string or a document sentence. No pin added by this pass reads document wording
    (`docs/WRITING_RULES.md` rule 4).
11. `git diff --stat tests/golden` prints nothing, the set is the same 88 `.tf` files under the four cases, and
    `tests/test_golden_files.py::test_golden_file_set_matches` and
    `tests/test_resource_mapping.py::test_emitted_types_match_goldens` pass. No golden regeneration command runs.
12. The `src/` and `tests/` edits 14D.2 writes are comment and docstring lines: `python3 -m pytest -p
    no:cacheprovider tests/test_interfaces.py tests/test_parse_network.py tests/test_property_coverage.py
    tests/test_round_trip.py tests/test_coverage_matrix.py` passes before 14D.3 adds a pin, and every finding
    text in `CONVERSION_REPORT.txt` for the fixture is unchanged.
13. `backlog.md` holds the decision sentence and entries for the three readings under What this decision does not
    settle, and no sentence that calls the emit choice open. `to-do.md` names this pass as its current feature
    with pieces 14D.1 to 14D.5, holds no 14D open piece, holds no virtual-wire item in the open-decisions list,
    and names the follow-up once.
14. Gate, measured single-threaded on the tree that holds 14D.1 to 14D.4, against the baseline measured 2026-12-09
    on this tree before the pieces: `ruff check .` at ruff 0.17.6 (the version `requirements.txt` pins) prints
    `All checks passed!`; `ruff format --check .` prints `120 files already formatted`;
    `python3 tools/check_documents.py` prints `Every document agrees with measurement.`; and
    `python3 -m pytest -p no:cacheprovider` exits 0 with 58 test modules and 2,049 collected pins (2,047 measured
    before the pass, plus the two pins 14D.3 writes), the same 4 skips, which are the pins that run the `tflint`
    binary and are skipped because it is absent on this machine. The pass records its wall time in
    `agent-status.md`; the baseline wall time was 7 m 35 s. Terraform is v1.16.2 locally and CI pins 1.16.7.
15. The commit is in the conventional-commits style, names the pieces, and the worktree is not merged: the merge
    is part of the review (`REVIEW.md`).

## References

Provider and schema reads, taken 2026-12-09:

- `/usr/bin/terraform`, Terraform v1.16.2; `terraform init -backend=false -input=false` then
  `terraform providers schema -json` for `PaloAltoNetworks/panos ~> 2.0.15` (the version
  `tests/golden/<case>/<unit directory>/provider.tf` pins). Schema held at `/tmp/opencode/schemaprobe/schema.json`.
- Provider checkout `/home/ryan/external/terraform-provider-panos`, `v2.0.15-1-g1151333`:
  `docs/resources/virtual_wire.md`, `internal/provider/virtual_wire.go`, `go.mod` line 6, which names
  `github.com/PaloAltoNetworks/pango v0.10.3-0.20261019143115-98917c80781c`.
- The same pango module read from the module proxy at `/tmp/opencode/pango/src/github.com/PaloAltoNetworks/pango@v0.10.3-0.20261019143115-98917c80781c`:
  `network/virtualwire/entry.go:18`, `network/interface/ethernet/entry.go:1349-1360`,
  `network/interface/ethernet/subinterface/layer3/entry.go:18`,
  `network/interface/aggregate/subinterface/layer3/entry.go:18`, `network/interface/tap` (no such package:
  `network/interface/` holds `aggregate`, `ethernet`, `loopback`, `tunnel`, `vlan`).
  `network/subinterface/ethernet/layer3/entry.go:18` states the same ethernet suffix; no file under
  `internal/provider/` imports `network/subinterface`.
- PAN-OS Python SDK `panos/network.py` (`develop` branch, `/tmp/opencode/pan_net_develop.py`): `VirtualWire`
  at line 743 with `tag` written to `tag-allowed` at line 773, and `Layer3Subinterface` reading `/layer3/units`
  at line 991.
- The published page for the same document, `https://registry.terraform.io/providers/PaloAltoNetworks/panos/latest/docs/resources/virtual_wire`.
  The reading above is the checkout's `docs/resources/virtual_wire.md` at `v2.0.15`, which is the same generated
  document.

PAN-OS 11.2 documentation pages read 2026-12-09:

- `https://origin-docs.paloaltonetworks.com/content/techdocs/en_US/ngfw/help/11-2/network/network-virtual-wires.html`
  — Virtual Wire Settings: name, two Ethernet interfaces, Tag Allowed, Multicast Firewalling, Link State Pass
  Through, and the note that a virtual wire subinterface must use a tag absent from the parent's Tag Allowed list.
- `https://origin-docs.paloaltonetworks.com/content/techdocs/en_US/ngfw/help/11-2/network/network-interfaces/virtual-wire-subinterface`
  — Virtual Wire Subinterface Settings: numeric suffix 1-9,999, Comment, Tag 0-4,094, Netflow Profile, IP
  Classifier, Virtual Wire, Virtual System, Security Zone.
- `https://origin-docs.paloaltonetworks.com/content/techdocs/en_US/ngfw/help/11-2/network/network-interfaces/virtual-wire-interface.html`
  — Virtual Wire Interface Settings: interface name, Comment, Interface Type, the virtual wire assignment, Virtual
  System, Security Zone, and no Tag field.

Tree paths this pass reads or the pieces change:

- `src/container_coverage.py` (the row, and `DESTINATION_KINDS`), `src/entry_coverage.py` (`matrix_row_for`,
  `covering_row`, `row_detail`, `EntryLedger.destination`), `src/resource_mapping.py` (`INTERFACE_RESOURCE_TYPES`,
  `LOCATION_SCHEMA`, `DATA_SOURCE_SCHEMA`, `EMITTED_TYPES`, `COVERAGE_MATRIX`), `src/panorama_to_terraform.py`
  (`parse_interfaces`, `_interface_tag`, `_emit_ethernet_interface`, `_emit_interface_resource`).
- `tests/fixtures/interfaces_ethernet.xml`, `tests/fixtures/interfaces_other.xml`,
  `examples/sample_panorama_config.xml`, `tests/golden/`, `tests/test_golden_files.py` (the regeneration
  procedure), `tests/conftest.py` (`provider_schemas`, the skip rule for the schema fixture).
- `docs/COVERAGE_MATRIX.md`, `docs/RESOURCE_MAPPING.md`, `docs/WATCHED_RULES.md`, `docs/WRITING_RULES.md`,
  `backlog.md`, `to-do.md`, `agent-status.md`, `REVIEW.md`.

## Implementation record

Measured on this tree 2026-12-09, after the five pieces, in four commits.

- **14D.1** replaced the open-choice sentences in `docs/COVERAGE_MATRIX.md` §Testing methodology with the decision
  stated as a measurement: 2026-12-09, Terraform v1.16.2, provider `PaloAltoNetworks/panos ~> 2.0.15`, the seven
  attributes `panos_virtual_wire` declares, and `network/virtual-wire/entry/<name>` as the path the provider writes
  it at. The section names the four captured fields the nested-block pin measures (`comment`, `mode`, `tag`, `type`),
  says `comment` and `mode` reach a value line, and says `tag` reaches no printed line for this kind. The same
  section now names the two declared unit types and the `layer3/units` level they sit at. `docs/RESOURCE_MAPPING.md`
  states the decision in the `panos_ethernet_interface` row and in the paragraph under `INTERFACE_RESOURCE_TYPES`, and
  both name §Testing methodology as the owner. No URL was added to either document.
- **14D.2** rewrote five comments and docstrings, and no behaviour line: the virtual-wire unit loop and the mode
  branch in `src/panorama_to_terraform.py`, the `EMITTED_TYPES` network comment in `src/resource_mapping.py`, the
  module docstring of `tests/test_interfaces.py`, and the header comment of `tests/fixtures/interfaces_ethernet.xml`.
  The fixture keeps its 71 lines, so every source line number a report prints is unchanged.
- **14D.3** added the two pins to `tests/test_interfaces.py`. `test_the_virtual_wire_unit_prints_the_parent_interface_type`
  runs the pipeline on `tests/fixtures/interfaces_ethernet.xml`, reads every `.tf` file the run writes for the string
  `panos_virtual_wire`, and compares the type of the block for `ethernet1/4.1` with `INTERFACE_RESOURCE_TYPES["ethernet"]`.
  `test_the_pinned_schema_names_no_type_for_a_virtual_wire_unit` reads `provider_schema` and `provider_data_schemas`
  from `tests/conftest.py` and holds the three schema facts this file states, each confirmed against the schema before
  it was asserted.
- **14D.4** kept the destination-kind rule in the `nested-block` entry in `backlog.md`, dropped the open-choice
  sentence, and added one entry for each reading under What this decision does not settle. `to-do.md` drops 14D from
  the Epic 14 open-piece list and from the open-decisions paragraph, keeps the current-feature section, and names the
  follow-up once in the Epic 14 section.
- **14D.5** measured the gate on this tree: `ruff check .` at ruff 0.17.6 prints `All checks passed!`;
  `ruff format --check .` prints `120 files already formatted`; `python3 tools/check_documents.py` prints `Every
  document agrees with measurement.`; `python3 -m pytest -p no:cacheprovider` exits 0 over 58 test modules with 2,049
  collected pins, 2,045 passed and 4 skipped, in 8 m 18 s (497.95 s in the pytest report, 8 m 48 s of wall time). The
  baseline was 2,047 collected, 2,043 passed and 4 skipped in 7 m 35 s, so the two new pins are the only movement in
  the count. `git diff --stat tests/golden` prints nothing, and the golden set is the same 88 `.tf` files.

### Corrections to this plan

- Criterion 6 states the run "writes the same bytes". It holds for every file the run writes except the two lines of
  `SOURCE.txt` that record the fixture's own size and sha256: 14D.2 lengthens the fixture header comment, and the
  record names the input bytes, so `size` moves from 2683 to 2725 and the digest moves with it. The comparison
  against the run taken before the edits, `/tmp/opencode/vwprobe-before` against `/tmp/opencode/vwprobe-after`,
  prints that pair and nothing else.
- The mode comment in `_emit_ethernet_interface` stated "the provider has no separate resource type for them", which
  criterion 1 contradicts. It is corrected in the 14D.2 commit, as the rule that a claim the code contradicts is
  corrected in the same commit.
- Criterion 3 named 7 lines before the pieces and names no line now. The two sentences the command cannot pair on one
  line, the 14D entry in `to-do.md` and the fixture header comment, were rewritten as the criterion states.
- Reading 3 and the §Testing methodology sentence named `network/subinterface/ethernet/layer3` as the pango package
  that writes the two unit types. Measured again 2026-12-10 against the provider at `v2.0.15` and the pango module
  `go.mod` names: `panos_ethernet_layer3_subinterface` is written by
  `network/interface/ethernet/subinterface/layer3/entry.go:18` at
  `network/interface/ethernet/$parent/layer3/units/$name`, and `panos_aggregate_layer3_subinterface` by
  `network/interface/aggregate/subinterface/layer3/entry.go:18` at
  `network/interface/aggregate-ethernet/$parent/layer3/units/$name`. `network/subinterface/ethernet/layer3` states
  the ethernet suffix and no file under `internal/provider/` imports it. The decision does not move: neither level
  is a `virtual-wire/units` level.
- The 14D.5 record pairs `8 m 18 s` with `497.95 s in the pytest report` and `8 m 48 s of wall time`. Measured
  2026-12-10 on this tree: `python3 -m pytest -p no:cacheprovider` prints `2045 passed, 4 skipped in 459.23s` and
  the command took 8 m 17.6 s. The same command on a copy of `ae20ba5` prints `2043 passed, 4 skipped in 403.03s`
  and took 7 m 22.6 s. The two collected counts, 2,049 and 2,047, and the 4 skips agree with the record.
