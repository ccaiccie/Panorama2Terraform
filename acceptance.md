# Acceptance — Epic 14E: the run emits the virtual-wire object

The standalone virtual wire: the entry the provider writes at `network/virtual-wire/entry/<name>`, the pair of
ethernet interfaces it connects. The run reads it as nothing today: the entry lands in the ledger as `unaccounted`, the console names it
under `Entry Coverage`, `MANUAL_SETUP_REPORT.txt` names it, and it reaches no `.tf` file, data file or import
row, because no parse method reads the container. This piece lands the object:
one `panos_virtual_wire` resource per entry, carrying the seven attributes the pinned schema declares — `name`,
`location`, `interface1`, `interface2`, `tag_allowed`, `link_state_pass_through { enable }` and
`multicast_firewalling { enable }`. The 14D unit decision stands: a virtual-wire or tap unit still prints as
`panos_ethernet_interface` with a `virtual_wire` block, and this piece changes no byte of that print. The unit
tag value and the level a live export writes for a unit stay open facts in `backlog.md`, and this piece emits
neither.

Every fact below is measured on this tree (2026-12-16) with the change applied in a scratch copy — the
converter, the full test suite, the ruff 0.17.6 gate — and the plan quotes the bytes those runs wrote.

## The decisions this plan takes

### The fixture

`tests/fixtures/virtual_wire.xml` — a dedicated fixture, snake_case per the convention the fixtures hold. The
14D pin `tests/test_interfaces.py::test_the_virtual_wire_unit_prints_the_parent_interface_type` asserts that
no file the run writes for `tests/fixtures/interfaces_ethernet.xml` contains `panos_virtual_wire`, so a new
fixture is the only shape that measures the piece. It holds the two ethernet entries the wire names, in
virtual-wire mode with the tag values the 14D print reads and prints no line for, and the wire entry beside
them — so it also measures that the 14D print is unchanged. The scratch's layer-3 parent is dropped: the object
names the pair directly, and a parent would print a resource none of the piece's pins reads.

```xml
<?xml version="1.0"?>
<!-- Virtual-wire object. The provider writes panos_virtual_wire at
     network/virtual-wire/entry/<name>: one entry that names the pair of
     interfaces the wire connects, the tag-allowed value, and the two enable
     blocks. The two interfaces are ethernet entries in virtual-wire mode; the
     run prints each of them as panos_ethernet_interface with a virtual_wire
     block, and the wire entry itself prints as panos_virtual_wire. -->
<config version="10.0.0" urldb="paloaltonetworks">
  <devices>
    <entry name="localhost.localdomain">
      <vsys>
        <entry name="vsys1">
          <network>
            <interface>
              <ethernet>
                <entry name="ethernet1/1">
                  <mode>virtual-wire</mode>
                  <virtual-wire>
                    <tag>100</tag>
                  </virtual-wire>
                </entry>
                <entry name="ethernet1/2">
                  <mode>virtual-wire</mode>
                  <virtual-wire>
                    <tag>200</tag>
                  </virtual-wire>
                </entry>
              </ethernet>
            </interface>
            <virtual-wire>
              <entry name="vw-office">
                <interface1>ethernet1/1</interface1>
                <interface2>ethernet1/2</interface2>
                <tag-allowed>100-200</tag-allowed>
                <link-state-pass-through>
                  <enable>yes</enable>
                </link-state-pass-through>
                <multicast-firewalling>
                  <enable>no</enable>
                </multicast-firewalling>
              </entry>
            </virtual-wire>
          </network>
        </entry>
      </vsys>
    </entry>
  </devices>
</config>
```

### The location answer for a vsys-scoped wire

The pinned provider declares `ngfw`, `shared` and `template` location sub-blocks for the type, and no `vsys`
and no `device_group` (measured 2026-12-09, in the 14D pass). The `LOCATION_SCHEMA` row states exactly
that: the `panos_vlan_interface` row verbatim — the other interface-family type with the same three
sub-blocks — landing after the vlan row, with the comment the tree's rows carry:

```text
    # The virtual-wire object places like the vlan interface: the pinned provider declares `ngfw`,
    # `shared` and `template` for it. `template_stack` is the sub-block the placement rule cannot
    # reach for a config entry, so the row states none of it (F16.1).
    "panos_virtual_wire": {
        "ngfw": ("ngfw_device",),
        "shared": (),
        "template": ("name", "ngfw_device", "panorama_device"),
    },
```

The row states no `vsys` because the provider declares none, and no `template_stack` for the F16.1 reason
the comment above states. The consequences, measured for the fixture chain (device `localhost.localdomain`
placeholder plus `vsys1`, no template, no device group):

- the emitted location is `location = { template = { name = "Shared" } }` — the placement rule answers the
  template placeholder, because the type has no `vsys` sub-block;
- `MANUAL_SETUP_REPORT.txt` carries exactly two lines for the wire entry, in the two sections the tree already
  holds:

```
  panos_virtual_wire "vw-office" (dg: Shared, vsys: vsys1, device: localhost.localdomain): vsys dropped because panos_virtual_wire has no location.vsys sub-block; place the object in the virtual system by hand
  panos_virtual_wire "vw-office" (dg: Shared, vsys: vsys1, device: localhost.localdomain): location.template.name is the "Shared" placeholder because the export places this entry in no template; the entry sits on the PAN-OS "this device" placeholder, so the export names no firewall that takes a template
```

A device-level wire — no virtual system to drop — reaches only the placeholder line; the kitchen-sink
record's wire is that shape, carrying the same template location (measured).

The derivations hold with no separate edit, measured: `_TEMPLATE_SCOPED_TYPES` is derived from `LOCATION_SCHEMA`
(a row with no `device_group` sub-block and not a scope type joins it), so the template-scoped pin holds; the
containment rule reads the row against the `DATA_SOURCE_SCHEMA` row, which already declares all three
sub-blocks the new row states, so it holds; and the mirror pin counts the types both provider sets declare,
where this type already stands, so 126 does not move. The full suite is green with only the row added.

### The seven attributes and the print shape

- `name` — required; the entry name through the string rule (`name = "vw-office"`).
- `location` — required; the placement rule's answer above.
- `interface1`, `interface2` — the pair, emitted through the one naming rule: `name_ref` against
  `IFACE_SCOPES` with the wire as the referrer. A reference to the pair declared in this run resolves to
  `panos_ethernet_interface.<local>.name` (F2.6, F6.10.2 — the wire emits after the interfaces, so the lookups
  resolve to declared resources); a name the rule resolves outside the referrer's unit, a brownfield interface,
  or a data-block miss stays the plain name, and the emitter quotes the string.
- `tag_allowed` — the provider declares it a string, the allowed 802.1q VLAN tags, and its own test states
  `"100-200"`: a tag range, not a yes/no. The emitter prints the export's text as it stands; a wire that
  states no value prints no line (F4.3 rule 3).
- `link_state_pass_through`, `multicast_firewalling` — Pango marks every wire field an optional pointer
  (omitempty), so a block exists only when the export configures it. The capture keeps `None` when the export
  holds no container for the block — which distinguishes absent from stated-`no` — and `True`/`False` when it
  does, from the `enable` child's `yes`/`no`; the emitter prints the block only when the value is not `None`.
  Measured: `yes` prints `enable = true`, `no` prints `enable = false`, and the record's wire prints neither.

The bytes the fixture run writes, in the unit directory the manifest names (`vsys1_b3e94a35`):

```hcl
# Virtual Wire Configurations
# Each wire names the pair of interfaces it connects.

resource "panos_virtual_wire" "vw_office_f8ee8002" {
  location = {
    template = {
      name = "Shared"
    }
  }
  name = "vw-office"
  interface1 = panos_ethernet_interface.ethernet1_1_c51d4f52.name
  interface2 = panos_ethernet_interface.ethernet1_2_e5657c78.name
  tag_allowed = "100-200"
  link_state_pass_through = {
    enable = true
  }
  multicast_firewalling = {
    enable = false
  }
}
```

The local names carry the source-identity hash (F2.7), deterministic per fixture. The kitchen-sink record's
bytes — the minimal body, the two references and nothing else — are the same shape with the record's identity
hash, in `shared_a6577c11`.

The parse method reads the five content keys through the readers the container's shape uses (`_get_text` for the
two interface names and the tag value, the `enable` child for the two blocks), marks the entry with its name and
the five scope facts, and guards the nameless entry with the same `mark_skipped` the other parse methods hold.
Property parity holds by construction: the parse sets all five keys on every wire and the emitter reads all
five, so the run reports no property finding. Measured:
`CONVERSION_REPORT.txt` names the wire
`emitted panos_virtual_wire captured: interface1, interface2, link_state_pass_through, multicast_firewalling, tag_allowed`.

### The file, the dispatch and the order rule

- `virtual_wires.tf` — the wire emitter gets its own file: `write_unit_file` writes whole-file content, so two
  writers on one file name collide. The file is a per-unit part (F6.10.3), written through `UnitText` with the
  header, `out.add(wire, text)` per entry, and `out.write()` — the shape `generate_interfaces` uses. Measured:
  the file lands only in the units that hold a wire.
- The dispatch: `generate_run` calls `tf_gen.generate_virtual_wires(results["virtual_wires"])` immediately
  after `generate_interfaces` — the F2.6 order rule, interfaces first so the wire's references resolve to
  declared resources.
- `PARSE_ORDER`: `("virtual_wires", "parse_virtual_wires")` right after the interfaces entry. Every key is a
  generator parse method, and no entry point calls a parse method directly.
- `COUNT_LINES`: `("virtual_wires", "virtual wires")` — the console summary gains `- 1 virtual wires`
  (measured). No pin reads the table or the summary, so the row moves no count.
- The help text: the network-objects line names `virtual_wires.tf`.

`EMITTED_TYPES` gains `"panos_virtual_wire"` after `"panos_aggregate_layer3_subinterface"`, and the network
comment above the interface kinds is rewritten: the comment today says the type "is not emitted here", which is
false once the object lands. `NOT_EMITTED_TYPES` holds only `panos_schedule` and does not move. The
`COVERAGE_MATRIX` row, eight fields, lands before the `panos_virtual_router` row:

```text
    {
        "resource": "panos_virtual_wire",
        "xml_element": "virtual-wire/entry",
        "xml_name": "vw-office",
        "emitted_name": "vw-office",
        "fixture": "virtual_wire.xml",
        "output_file": "virtual_wires.tf",
        "emitter": ("generate_virtual_wires",),
        "properties": (
            "interface1",
            "interface2",
            "link_state_pass_through",
            "multicast_firewalling",
            "tag_allowed",
        ),
    },
```

The container row lands after the `ipv6/address` row in `CONTAINER_TABLE`:

```text
    # The virtual-wire object: the pair of interfaces the provider writes panos_virtual_wire for,
    # at the container beside the interface kinds.
    ContainerRow("parse_virtual_wires", "network/virtual-wire", "emitted", "panos_virtual_wire"),
```

The path does not suffix-match the 14D nested-block row at `network/interface/virtual-wire/units`, so the two
rows coexist; the path segments appear in the parse method's findall pattern, so the container pin holds; and
the row's note names the type the matrix row and `EMITTED_TYPES` carry in the same commit.

### What stays out

- The unit tag value and the unit nesting — the open facts in `backlog.md`. The object names the pair; neither
  the tag a unit states nor the level a unit sits at reaches a printed line, and the two 14D pins hold that.
- No `tag`, `comment`, `parent` or mode attribute: the pinned schema declares none for the type, so the emitter
  prints none.
- The 14D print is untouched: the `virtual_wire = {}` blocks on `panos_ethernet_interface` are unchanged, and
  the two 14D pins pass unchanged (measured: the full suite is green with both). Criterion 4 names them.

## The pieces

### 14E.1 — the object, in one commit

Measured: every part forces the next, and no split leaves the suite green. The container row's note must name a
type in `EMITTED_TYPES` in the same commit (`tests/test_container_coverage.py::test_emitted_rows_name_a_provider_resource`);
the count-scope pin reads the container table through the matrix rule, so the container row, the matrix row and
the 49→50 move land together; `EMITTED_TYPES` forces a golden that emits the type, the golden needs the record
wire, and the record forces the import, ownership, gate and manifest moves.

Files: `tests/fixtures/virtual_wire.xml` (new); `src/container_coverage.py` (the row);
`src/panorama_to_terraform.py` (`parse_virtual_wires`, `generate_virtual_wires`, `_emit_virtual_wire`,
PARSE_ORDER, COUNT_LINES, the `generate_run` dispatch, the help line); `src/resource_mapping.py` (the
EMITTED_TYPES entry and the network comment rewrite, the LOCATION_SCHEMA row, the COVERAGE_MATRIX row);
`docs/COVERAGE_MATRIX.md` (the table row — check 2 reads the code row, so the doc row lands in this commit);
`tests/fixtures/kitchen_sink.xml` (the record wire); `tests/golden/kitchen_sink/shared_a6577c11/virtual_wires.tf`
(new); `tests/conftest.py` (CORPUS_ROWS); `tests/test_golden_files.py` (the docstring count); and the pin moves
in the list below. Pins written: none. Pins moved: the ten moves in the list below.

No code comment or printed string names the piece: the comments state the object in plain words and the
F-numbers the tree already uses.

### 14E.2 — the pins

Files: `tests/test_virtual_wire.py` (new); `README.md` §Testing (the module entry — the layout pin and check 6
read the index, so the entry lands with the module). Pins written:

- `tests/test_virtual_wire.py::test_the_virtual_wire_entry_emits_one_resource_block` — the block carries the
  name, the tag-allowed string, both enable blocks with the export's values, and the template-placeholder
  location.
- `tests/test_virtual_wire.py::test_the_wire_interface_references_resolve_inside_the_unit` — the two references
  are the `panos_ethernet_interface` declarations the same run writes in `interfaces.tf`, and no plain name
  stands in.
- `tests/test_virtual_wire.py::test_the_virtual_wire_vsys_entry_reaches_the_two_report_lines` —
  `MANUAL_SETUP_REPORT.txt` carries the vsys-drop line and the placeholder line for the wire entry.
- `tests/test_virtual_wire.py::test_the_virtual_wire_file_is_written_only_for_the_wire_unit` —
  `virtual_wires.tf` is one per-unit part in the unit the manifest names, and the header states the file's
  kind.

All four read the run's output, not source text or document wording.

### 14E.3 — the documents and the record

Files: `docs/RESOURCE_MAPPING.md` — the `panos_ethernet_interface` row and the paragraph under
`INTERFACE_RESOURCE_TYPES`: the text "the run emits no `panos_virtual_wire`, because that type is the object at
`network/virtual-wire/entry`, which the tool parses nowhere" is rewritten — the object emits from that
container, the unit decision stands. `docs/COVERAGE_MATRIX.md` §Testing methodology — the 2026-12-09 passage:
"a container this tool parses nowhere" and "emits no `panos_virtual_wire` for it" are rewritten — the unit
decision stands and the object now emits from the container; the rest of the passage, the parent measurement
and the nested-block pin, holds. `backlog.md` — the entry "The corpus holds no virtual wires entry ... has no
container row, no parse method and no emitter" closes, the piece fills its gap; the 14D decision record above
it gains the clause that the object now emits from the container and the unit decision stands; the tag-value
and unit-level entries stay, they are the open facts. `agent-status.md` — the gate record. Pins written: none. Pins moved: none.

## Corpus and golden moves

- `CORPUS_ROWS` in `tests/conftest.py`: the fixture joins the corpus glob, so `accepted` moves 69→70 and
  `read` 68→69 in the same commit as the fixture; `refused` 3 does not move. The pin reads the table through
  ast.
- The record wire: `tests/fixtures/kitchen_sink.xml`, the device-level `<network>` under
  `localhost.localdomain`, after the `</interface>` that closes the interface kinds:

```xml
        <virtual-wire>
          <entry name="vw-office">
            <interface1>ethernet1/1</interface1>
            <interface2>ethernet1/2</interface2>
          </entry>
        </virtual-wire>
```

  The minimal shape: the two references, no tag-allowed and no enable block — the golden pins the minimal body,
  the fixture the full body. The record's device-level `ethernet1/1` and `ethernet1/2` are the pair, so the
  golden's references resolve inside `shared_a6577c11`.
- The golden: `python3 src/panorama_to_terraform.py tests/fixtures/kitchen_sink.xml --output-dir /tmp/gold`,
  then `cp /tmp/gold/shared_a6577c11/virtual_wires.tf tests/golden/kitchen_sink/shared_a6577c11/`. Measured:
  the run writes 63 `.tf` files (62 before), the diff against the committed set is exactly the one new file
  (the run's `site.auto.tfvars` files are artifacts and enter no golden), and `tests/test_golden_files.py`'s
  docstring count moves 62→63 with the file.
- `CORPUS_GAPS`: no entry changes. Measured: the fixture emits cleanly, so it contributes zero gaps, and the
  gaps pin — the per-fixture counts and the set of fixtures with gaps — holds against the unchanged table.

## The pin moves the object forces

Measured, with the full suite green once all of them land:

1. `tests/conftest.py` CORPUS_ROWS — accepted 69→70, read 68→69 (the fixture joins the corpus).
2. `tests/test_entry_coverage.py::test_every_name_guard_records_the_entry_it_reads` — 63→64 guards (the parse
   method's name guard) and the docstring sentence.
3. `tests/test_round_trip.py::test_the_count_scope_is_the_scan_scope_read_through_one_rule` — 49→50 count rows
   and the docstring (the container row and the matrix row put the type in the scan scope).
4. `tests/test_round_trip.py::test_the_import_count_is_read_inside_the_run_s_unit_set` — 41→42 import blocks
   and the docstring (the record's wire is one more resource in a marked unit); the 16 round-trip facts do not
   move, measured: the wire sits outside the second run's unit set.
5. `tests/test_sanity_gate.py::test_the_block_rules_read_the_whole_codebase_for_a_partial_run` —
   (62, 8, 72)→(63, 8, 73) and the docstring (one more `.tf` file and one more resource in the codebase set).
6. `tests/test_codebase_state.py::test_the_run_rows_replace_the_codebase_rows_for_the_rows_the_run_built` —
   ownership 70→71 and the docstring;
   `tests/test_codebase_state.py::test_the_run_reads_the_existing_records_through_the_readers_the_shapes_owners_state`
   — ownership 70→71 and the docstring (the codebase reads 11, 70, 9, 3; the merge answers 11, 71, 9, 3).
7. `tests/test_state_coverage.py::test_the_reference_source_is_read_as_data_through_the_readers_the_shape_owners_state`
   — ownership 70→71 and the docstring;
   `tests/test_state_coverage.py::test_the_table_rows_are_the_measured_pairs` — MEASURED_ROWS 48→49 and
   MEASURED_TYPES_WITH_PAIRS 34→35 and the comment block (the wire reaches a pair through `tag_allowed`; no
   parse key and attribute name differ, so the differing-pair and table-row constants do not move).
8. `tests/test_unit_manifest.py::test_the_units_the_run_names_are_the_units_it_wrote_files_inside` — outside
   60→61 and the docstring;
   `tests/test_unit_manifest.py::test_a_declared_mode_that_disagrees_with_the_record_is_refused_and_writes_no_file`
   — 85→86 files, 63→64 of them `.tf`, and the docstring.
9. `tests/test_golden_files.py` docstring — 62→63.
10. `README.md` §Testing — the module entry (14E.2).

## Acceptance criteria

For 14E.1:

1. A run on `tests/fixtures/virtual_wire.xml` into a fresh directory exits 0 and writes `virtual_wires.tf` in
   the unit directory the manifest names, with the bytes quoted above (the local names carry the source-identity
   hash and are deterministic per fixture).
2. The same run's `CONVERSION_REPORT.txt` names the wire `emitted panos_virtual_wire` with
   `captured: interface1, interface2, link_state_pass_through, multicast_firewalling, tag_allowed`, names no
   `unaccounted` line, and the console names no container the parser does not read.
3. The kitchen-sink golden diff is exactly `tests/golden/kitchen_sink/shared_a6577c11/virtual_wires.tf` (new),
   the kitchen-sink set is 63 `.tf` files, and `tests/test_golden_files.py`'s docstring names 63.
4. The two 14D pins pass unchanged:
   `tests/test_interfaces.py::test_the_virtual_wire_unit_prints_the_parent_interface_type` and
   `tests/test_interfaces.py::test_the_pinned_schema_names_no_type_for_a_virtual_wire_unit`.
5. The full suite exits 0 with the ten moves landed; `ruff check .` and `ruff format --check .` are clean at
   ruff 0.17.6.
6. `python3 tools/check_documents.py` reports the four check-1 findings — each claim for a pin 14E.2 writes
   names the module the tree does not have yet — and no other finding.
7. `grep -rn "14E" src tests` prints nothing: no code comment, docstring or printed string names the piece.

For 14E.2:

8. `tests/test_virtual_wire.py` passes offline — four subprocess runs on the fixture — and the four names exist;
   no pin reads source text or document wording.
9. The full suite exits 0, and `python3 tools/check_documents.py` prints `Every document agrees with
   measurement.`

For 14E.3:

10. `docs/RESOURCE_MAPPING.md` and `docs/COVERAGE_MATRIX.md` §Testing methodology state the object as emitted
    and the unit decision as standing, in the shape the rest of the documents use — the date, the provider
    version, the attributes the type declares — and no sentence calls the container one the tool parses nowhere.
11. `backlog.md` holds no entry for a gap the piece fills, and the tag-value and unit-level entries stay.
12. `agent-status.md` records the gate: `ruff check .` clean, `ruff format --check .` at 121 files, the suite
    exit 0 with the module and pin counts, and `python3 tools/check_documents.py` green.

The commit is in the conventional-commits style, names the pieces, and the worktree is not merged: the merge is
part of the review.

## Which document checks go green when

- The planning commit: check 1 is red by design — this file cites the four pins `tests/test_virtual_wire.py`
  writes, and 14E.2 has not landed, so each claim names a module the tree does not have yet. Checks 2-7 are
  green on the planning tree: no code or document row moves yet, the `to-do.md` rewrite names no pin, and
  check 5 does not read this file or the tracking markdown.
- After 14E.1: check 1 is still red (the module is not written); checks 2, 3, 4, 5, 6 and 7 are green — the
  document matrix row lands with the code row (check 2), no module exists yet (check 6), and no document the
  count rule reads states a test count (check 5).
- After 14E.2: check 1 is green (the module exists and defines the four names) and check 6 is green (the index
  names the module once). Every check is green.
- After 14E.3: every check stays green; the document rewrites add no claim and no count.

## References

- The pinned provider: `/home/ryan/external/terraform-provider-panos/docs/resources/virtual_wire.md`; Pango:
  `/home/ryan/external/pango/network/virtualwire/entry.go` — the XML child names, every field an optional
  pointer.
- The 14D decision and its measurement: the previous `acceptance.md` in git history, and
  `docs/COVERAGE_MATRIX.md` §Testing methodology.
- The open facts: `backlog.md`; the corpus and golden owners: `tests/conftest.py`, `tests/test_golden_files.py`.

## Corrections to this plan

- The three code blocks this plan quotes in `python` fences (the LOCATION_SCHEMA row, the COVERAGE_MATRIX row,
  the container row) fail `ruff format --check .` at ruff 0.17.6, which formats the code inside a `python`
  fence; the tree's documents carry no `python` fences. They are rewritten as `text` fences; the quoted code
  bytes are unchanged.