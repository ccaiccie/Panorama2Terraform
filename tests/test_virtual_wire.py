"""The virtual-wire object: the entry the provider writes at `network/virtual-wire/entry`.

One `panos_virtual_wire` resource per entry, carrying the attributes the pinned schema declares for the
type: the name, the location, the pair `interface1` and `interface2`, the tag-allowed value, and the two
enable blocks. The four pins read the run's output on `tests/fixtures/virtual_wire.xml`, the fixture that
holds the two ethernet entries in virtual-wire mode and the wire entry that names them; each pin runs the
converter once and reads what the run wrote. The unit decision stands: a virtual-wire unit still prints as
`panos_ethernet_interface` with the nested block, which `tests/test_interfaces.py` pins, and these pins
change no byte of that print.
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
