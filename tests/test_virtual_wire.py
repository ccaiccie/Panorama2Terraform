"""The virtual-wire object: the entry the provider writes at `network/virtual-wire/entry`.

One `panos_virtual_wire` resource per entry: `name` and `location` always, and the five content
attributes the pinned schema declares — the pair `interface1` and `interface2`, the tag-allowed value,
and the two enable blocks — each only when the entry states it, because Pango writes every wire field
an optional pointer. The four fixture pins read the run's output on `tests/fixtures/virtual_wire.xml`,
the fixture that holds the two ethernet entries in virtual-wire mode and the wire entry that names
them; each pin runs the converter once and reads what the run wrote. The two entry pins run the
converter on wire entries written to a temporary file — the shapes the corpus does not hold: an entry
that states no interface of the pair, and an entry that states only one. The unit decision stands: a
virtual-wire unit still prints as `panos_ethernet_interface` with the nested block, which
`tests/test_interfaces.py` pins, and these pins change no byte of that print.
"""

import re
from pathlib import Path

import unit_manifest
from conftest import FIXTURES_DIR, file_text, run_script, tf_files

# The fixture the four pins run: the two ethernet entries in virtual-wire mode and the wire that names
# the pair, the tag-allowed value, and the two enable blocks.
FIXTURE = "virtual_wire.xml"

# The five scope facts of the unit the fixture's wire sits in: the device placeholder, and the virtual
# system inside it. The manifest row names the directory the run writes for the unit.
WIRE_UNIT_FACTS = ("", "vsys1", "", "localhost.localdomain", "")


def _generate(tmp_path) -> dict[str, str]:
    """Run the converter on the fixture and return the `.tf` files the run wrote."""
    proc = run_script("panorama_to_terraform.py", str(FIXTURES_DIR / FIXTURE), "--output-dir", str(tmp_path))
    assert proc.returncode == 0, proc.stderr
    return tf_files(tmp_path)


def _wire_block(text: str) -> str:
    """The one resource block the fixture run writes, bytes included."""
    match = re.search(r'resource "panos_virtual_wire" "[^"]+" \{\n.*?\n\}', text, re.S)
    assert match is not None, text
    return match.group(0)


def _generate_stated(tmp_path, name: str, xml: str) -> tuple:
    """Run the converter on one wire entry written to a temporary file, and return its output.

    The two entry shapes the corpus does not hold are the shapes Pango's optional pointers allow: an
    entry that states no interface of the pair, and an entry that states only one. The pin writes the
    entry to a temporary file and reads the run it writes, so no fixture joins the corpus. The run
    exits 0 with no traceback — a sanity-gate FAIL exits non-zero, so the exit code is the gate's
    verdict — and the return is `(output_dir, files)`, the way the fixture pins read it.
    """
    source = tmp_path / name
    source.write_text(xml, encoding="utf-8")
    out = tmp_path / "out"
    proc = run_script("panorama_to_terraform.py", str(source), "--output-dir", str(out))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "Traceback" not in proc.stdout + proc.stderr
    return out, tf_files(out)


def _report_wire_lines(out) -> list:
    """The report's lines for the wire object, read from the run the entry pins made."""
    report = (out / "CONVERSION_REPORT.txt").read_text(encoding="utf-8")
    return [line for line in report.splitlines() if "panos_virtual_wire" in line]


def test_the_virtual_wire_entry_emits_one_resource_block(tmp_path):
    """The entry emits one resource block carrying the attributes the export states.

    The block carries the entry name through the string rule and the tag-allowed value as the export
    states it — a tag range, not a yes/no — and both enable blocks with the export's values: `yes` prints
    `enable = true` and `no` prints `enable = false`. The location is the placement rule's answer for a
    vsys-scoped wire: the template placeholder, because the pinned provider declares `ngfw`, `shared` and
    `template` for the type and no `vsys` sub-block.
    """
    text = file_text(_generate(tmp_path), "virtual_wires.tf")
    assert text.count('resource "panos_virtual_wire"') == 1, text
    block = _wire_block(text)
    assert 'name = "vw-office"' in block, block
    assert 'tag_allowed = "100-200"' in block, block
    assert "link_state_pass_through = {\n    enable = true\n  }" in block, block
    assert "multicast_firewalling = {\n    enable = false\n  }" in block, block
    assert 'location = {\n    template = {\n      name = "Shared"\n    }\n  }' in block, block


def test_the_wire_interface_references_resolve_inside_the_unit(tmp_path):
    """The pair resolves to the interface declarations the same run wrote, not to plain names.

    F2.6: the wires emit after the interfaces, so the pair the wire names resolves inside the referrer's
    unit and the emitter prints the reference, not the name. Both references are `panos_ethernet_interface`
    declarations the same run wrote in the unit's `interfaces.tf`, and no plain name stands in: neither
    interface line carries a quoted string.
    """
    files = _generate(tmp_path)
    interfaces = file_text(files, "interfaces.tf")
    wires = file_text(files, "virtual_wires.tf")
    declared = set(re.findall(r'resource "panos_ethernet_interface" "([^"]+)"', interfaces))
    assert declared, sorted(declared)
    refs = re.findall(r"^  interface[12] = (\S+)$", wires, re.M)
    assert len(refs) == 2, refs
    for ref in refs:
        resource_type, local, attribute = ref.split(".")
        assert resource_type == "panos_ethernet_interface", ref
        assert attribute == "name", ref
        assert local in declared, (ref, sorted(declared))
    assert not [line for line in wires.splitlines() if line.startswith("  interface") and '"' in line], wires


def test_the_virtual_wire_vsys_entry_reaches_the_two_report_lines(tmp_path):
    """The vsys-scoped wire reaches the two lines the report already holds for a dropped scope.

    The wire sits in a virtual system and the type declares no `vsys` location sub-block, so the report
    names the virtual system the object drops; and the export places the entry in no template, so the
    report names the template placeholder. Both lines name the entry and the scope facts the run read for
    it, in the two sections the report already holds.
    """
    _generate(tmp_path)
    manual = (tmp_path / "MANUAL_SETUP_REPORT.txt").read_text(encoding="utf-8")
    wire_lines = [line for line in manual.splitlines() if "panos_virtual_wire" in line]
    assert len(wire_lines) == 2, wire_lines
    prefix = '  panos_virtual_wire "vw-office" (dg: Shared, vsys: vsys1, device: localhost.localdomain):'
    assert all(line.startswith(prefix) for line in wire_lines), wire_lines
    assert any(
        "vsys dropped because panos_virtual_wire has no location.vsys sub-block" in line for line in wire_lines
    ), wire_lines
    assert any('location.template.name is the "Shared" placeholder' in line for line in wire_lines), wire_lines


def test_the_virtual_wire_file_is_written_only_for_the_wire_unit(tmp_path):
    """The file is one per-unit part in the unit the manifest names, and the header states the file's kind.

    F6.10.3: a per-unit file names its unit only by its directory, so the run writes `virtual_wires.tf`
    inside the one unit directory the manifest names for the wire's entry, and no other unit holds the
    file. The header states the file's kind: the virtual wire configurations, each wire naming the pair of
    interfaces it connects.
    """
    files = _generate(tmp_path)
    rows = unit_manifest.parse_rows((tmp_path / unit_manifest.MANIFEST_FILE).read_text(encoding="utf-8"))
    row = next(r for r in rows if tuple(r[key] for key in unit_manifest.FACT_KEYS) == WIRE_UNIT_FACTS)
    wire_parts = {key for key in files if Path(key).name == "virtual_wires.tf"}
    assert wire_parts == {f"{row['directory']}/virtual_wires.tf"}, sorted(wire_parts)
    text = file_text(files, "virtual_wires.tf")
    assert text.startswith("# Virtual Wire Configurations\n# Each wire names the pair of interfaces it connects.\n")


def test_an_entry_that_names_no_interface_still_emits_the_resource_it_states(tmp_path):
    """An entry that names no interface of the pair still emits the resource it states.

    Pango marks the wire fields optional pointers and the pinned provider declares both interface
    attributes optional — only `name` and `location` are required — so the export can hold an entry
    that states only the tag-allowed value. The run writes the resource with the name, the
    template-placeholder location and the tag-allowed value, prints no interface line and no enable
    block, and exits 0 with no traceback. The report is honest: it names the entry `emitted` with
    the keys the entry states, and the resource carries exactly those keys with the two the schema
    requires.
    """
    out, files = _generate_stated(
        tmp_path,
        "wire_no_pair.xml",
        '<?xml version="1.0"?>\n<config version="10.0.0" urldb="paloaltonetworks">\n  <devices>\n'
        '    <entry name="localhost.localdomain">\n      <vsys>\n        <entry name="vsys1">\n'
        "          <network>\n            <virtual-wire>\n"
        '              <entry name="vw-no-pair">\n'
        "                <tag-allowed>100-200</tag-allowed>\n"
        "              </entry>\n"
        "            </virtual-wire>\n"
        "          </network>\n"
        "        </entry>\n"
        "      </vsys>\n"
        "    </entry>\n"
        "  </devices>\n"
        "</config>\n",
    )
    text = file_text(files, "virtual_wires.tf")
    assert text.count('resource "panos_virtual_wire"') == 1, text
    block = _wire_block(text)
    assert 'name = "vw-no-pair"' in block, block
    assert 'tag_allowed = "100-200"' in block, block
    assert "interface1" not in block and "interface2" not in block, block
    assert "link_state_pass_through" not in block and "multicast_firewalling" not in block, block
    wire_lines = _report_wire_lines(out)
    assert len(wire_lines) == 1, wire_lines
    assert "emitted" in wire_lines[0], wire_lines
    assert "captured: tag_allowed" in wire_lines[0], wire_lines


def test_an_entry_that_names_one_interface_emits_that_one_line(tmp_path):
    """A half pair prints the one interface the entry states and no other.

    The pinned provider declares both interface attributes optional, so the export can hold an entry
    that states `interface1` only. The run writes the resource with the name, the
    template-placeholder location and the one interface line — the reference the naming rule
    resolves inside the unit, because the entry names an interface the same run declares — and
    prints no `interface2` line, no tag-allowed line and no enable block. The report is honest: it
    names the entry `emitted` with the one captured key.
    """
    out, files = _generate_stated(
        tmp_path,
        "wire_half_pair.xml",
        '<?xml version="1.0"?>\n<config version="10.0.0" urldb="paloaltonetworks">\n  <devices>\n'
        '    <entry name="localhost.localdomain">\n      <vsys>\n        <entry name="vsys1">\n'
        "          <network>\n            <interface>\n              <ethernet>\n"
        '                <entry name="ethernet1/1">\n'
        "                  <mode>virtual-wire</mode>\n"
        "                  <virtual-wire>\n"
        "                    <tag>100</tag>\n"
        "                  </virtual-wire>\n"
        "                </entry>\n"
        "              </ethernet>\n"
        "            </interface>\n"
        "            <virtual-wire>\n"
        '              <entry name="vw-half">\n'
        "                <interface1>ethernet1/1</interface1>\n"
        "              </entry>\n"
        "            </virtual-wire>\n"
        "          </network>\n"
        "        </entry>\n"
        "      </vsys>\n"
        "    </entry>\n"
        "  </devices>\n"
        "</config>\n",
    )
    text = file_text(files, "virtual_wires.tf")
    assert text.count('resource "panos_virtual_wire"') == 1, text
    block = _wire_block(text)
    assert 'name = "vw-half"' in block, block
    refs = re.findall(r"^  interface1 = (\S+)$", block, re.M)
    assert len(refs) == 1, refs
    resource_type, local, attribute = refs[0].split(".")
    assert resource_type == "panos_ethernet_interface", refs
    assert attribute == "name", refs
    declared = set(re.findall(r'resource "panos_ethernet_interface" "([^"]+)"', file_text(files, "interfaces.tf")))
    assert local in declared, (refs, sorted(declared))
    assert "interface2" not in block, block
    assert "tag_allowed" not in block, block
    assert "link_state_pass_through" not in block and "multicast_firewalling" not in block, block
    wire_lines = _report_wire_lines(out)
    assert len(wire_lines) == 1, wire_lines
    assert "emitted" in wire_lines[0], wire_lines
    assert "captured: interface1" in wire_lines[0], wire_lines
