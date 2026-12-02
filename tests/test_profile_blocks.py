"""F15.1 and F16.1: the seven security profile containers as output.

`resource_mapping.PROFILE_SHAPE` is the one table that states the shape of a profile container, because a profile
container sits under `profiles` and outside the `protocol` object, and the seventh container sits outside the
`profiles` group. The parse method (`PanoramaParser.parse_security_profiles`), the emitter
(`TerraformGenerator.generate_security_profiles`), the gate rule (`sanity_checks.check_profile_blocks`) and these
tests all read the same table through `resource_mapping.PROFILE_TABLE`, so no second table names a shape.
`tests/test_protocol_object.py` is where the one-shape-owner rule is pinned for the four shape tables.

Pins:

- the table against the live provider schema: one row per level the converter prints, the field names the provider
  declares, and the shape word for each field. `selects` states the choice for the rows `terraform validate` reads
  as exactly one attribute, and it is empty for the rest; `sensitive` is empty, because no profile field is marked
  sensitive, so `VALUE_VARIABLES` gains no row for a profile field;
- the row scope: the seven entry rows are the seven containers, every row hangs under one of them, and a choice row
  states its alternatives as its own fields, so the choice is the whole value for a row whose fields are all
  alternatives; a row that states a field beside its alternatives keeps the level word, so `selects` is a subset of
  its fields there;
- the seven `CONTAINER_TABLE` rows, the seven `COVERAGE_MATRIX` rows, the seven `EMITTED_TYPES` entries and the
  seven `LOCATION_SCHEMA` rows, with `PROFILE_TYPES` pinned against the `CONTAINER_TABLE` row notes so the decision
  has one owner;
- the parse read: the method reads the seven paths through the table and states no path of its own, and one mark per
  entry carries the five scope facts and the entry row's fields;
- the print: one block per entry in `security_profiles.tf`, in the entry row's order, the choice level prints the
  one key `selects` names, and an entry the choice rule cannot state prints no block, because the reason is held on
  that entry's own record;
- one negative test per gate rule, and the gate reporting no finding on a real run;
- the golden case for the seven containers.
"""

import ast
import inspect
import re
import textwrap
from pathlib import Path

import pytest

import container_coverage
import entry_coverage
import import_blocks
import resource_mapping
import sanity_checks
import xml_input
from conftest import FIXTURES_DIR, GOLDEN_DIR, TERRAFORM, run_script, tf_files

CONVERTER = "panorama_to_terraform.py"
FIXTURE = "security_profiles.xml"
OUTPUT_FILE = "security_profiles.tf"

# A block a test hand-writes is read by the rule, so the address a finding prints is this one.
LOCAL = "profile_00000000"

# The seven containers, and the entry the coverage matrix row names for each one. A pin that reads the fixture reads
# the entries through `_fixture_entries`.
ENTRIES = {
    "profiles/virus": "AV-Default",
    "profiles/spyware": "SPY-Default",
    "profiles/vulnerability": "VULN-Default",
    "profiles/url-filtering": "URL-Default",
    "profiles/file-blocking": "FB-Default",
    "profiles/wildfire-analysis": "WF-Default",
    "zone-protection-profile": "ZPP-Default",
}

# F15.2 and F16.1: the profile rows `terraform validate` (provider 2.0.15, Terraform 1.16.2, measured 2026-11-30
# and 2026-12-01) reads as exactly one attribute. Each row is written as `PROFILE_SHAPE` names it, and the names are
# the fields the row states that form the choice. Each of them refuses more than one of its alternatives and also
# refuses none. `selects` holds the value as the reader gets it, so each key is what the export states and each value
# is the name the row prints, which is the field the row states for that alternative.
#
# The two spellings depend on where the export puts the choice. The six rows the six containers have state it as the
# element's text, which pango reads as a string, so the key is the text and each mapping is the identity there. The
# rows the seventh container has state it as an element under the level, which pango reads as a nested attribute, so
# the key is the element name the table's `-` rule produces for the provider name: `predefined-rule`, `syn-cookies`
# and `block-ip`. A single-word alternative spells the same both ways.
CHOICE_ROWS = {
    "profiles/spyware/rules/action": (
        "alert",
        "allow",
        "block_ip",
        "default",
        "drop",
        "reset_both",
        "reset_client",
        "reset_server",
    ),
    "profiles/spyware/threat_exception/action": (
        "alert",
        "allow",
        "block_ip",
        "default",
        "drop",
        "reset_both",
        "reset_client",
        "reset_server",
    ),
    "profiles/spyware/botnet_domains/lists/action": ("alert", "allow", "block", "sinkhole"),
    "profiles/vulnerability/rules/action": (
        "alert",
        "allow",
        "block_ip",
        "default",
        "drop",
        "reset_both",
        "reset_client",
        "reset_server",
    ),
    "profiles/vulnerability/threat_exception/action": (
        "alert",
        "allow",
        "block_ip",
        "default",
        "drop",
        "reset_both",
        "reset_client",
        "reset_server",
    ),
    "profiles/url-filtering/credential_enforcement/mode": (
        "disabled",
        "domain_credentials",
        "group_mapping",
        "ip_user",
    ),
    # F16.1: the four rows the seventh container holds. `flood/tcp_syn` states `enable` beside its alternatives and
    # `scan_white_list` states `name`, so the choice is part of the value for those two rows and they keep the level
    # word; `net_inspection` and `scan/action` state no other field, so the choice is the whole value and the row is
    # a `one_of` row. `net_inspection` is grounded on the reading that refuses none, because the alternative `rule`
    # answers `Invalid Path Expression for Schema` for a block that writes it; `scan_white_list` is held on the
    # reading where its none answer is written as a member entry, because a set cannot be written as an empty object.
    "zone-protection-profile/flood/tcp_syn": ("red", "syn-cookies"),
    "zone-protection-profile/net_inspection": ("predefined-rule", "rule"),
    "zone-protection-profile/scan/action": ("alert", "allow", "block", "block-ip"),
    "zone-protection-profile/scan_white_list": ("ipv4", "ipv6"),
}

# The choice rows the export states as an element under the level, which the choice rule reads through the child
# branch, so their keys are spellings the `-` rule produces. The rest are read through the text branch, where the
# key is the text as the export states it.
ELEMENT_CHOICE = [
    "zone-protection-profile/flood/tcp_syn",
    "zone-protection-profile/net_inspection",
    "zone-protection-profile/scan/action",
]


def _container_of(path: str) -> str:
    """The container path a level path belongs to."""
    return next(c for c in resource_mapping.PROFILE_PATHS if path == c or path.startswith(c + "/"))


def _row(path: str) -> dict:
    """One row of the shape table, read through the table object the reader uses."""
    row = resource_mapping.PROFILE_TABLE.row(path)
    assert row is not None, path
    return row


def _fixture_entries(source=None) -> dict:
    """The fixture entries for each container, in the order the fixture holds them.

    `source` is the tree a pin already parsed, so a pin that reads the ledger's marks reads the same elements it
    marked.
    """
    if source is None:
        source = xml_input.parse_xml(FIXTURES_DIR / FIXTURE)
    return {path: source.root.findall(f".//{path}/entry") for path in resource_mapping.PROFILE_PATHS}


def _entry_level(entry, path: str):
    """The element the entry holds at the level `path` names, read through the table's spelling rule.

    None when the entry does not state the level, so a pin can tell which fixture entry carries which choice. The
    walk takes the level it is reading as the key for the spelling rule, which is the key the parse method takes,
    and it follows the same rule the parse follows for a `string_list` field: the entries it holds are its own
    children (F7.6), so the next part is read from the entry inside the element the field names.
    """
    table = resource_mapping.PROFILE_TABLE
    container = _container_of(path)
    node = entry
    level = container
    for part in path[len(container) :].split("/"):
        if not part:
            continue
        shape = table.row(level)["fields"][part]
        node = node.find(table.xml_name(part, level))
        if node is None:
            return None
        level = f"{level}/{part}"
        if shape == "string_list":
            node = node.find("entry")
            if node is None:
                return None
    return node


def _stated(path: str, entry) -> list:
    """The entry row's fields this entry states in the input, without the entry name.

    `xml_name` is the one rule that turns a table word into the element the input spells, so the fixture states a
    field when it holds the element that rule names for it.
    """
    table = resource_mapping.PROFILE_TABLE
    return sorted(
        field
        for field in _row(path)["fields"]
        if field != "name" and entry.find(table.xml_name(field, path)) is not None
    )


def _run(fixture: str, out_dir) -> dict:
    """Run the converter on one fixture and return the output files as text.

    The `.tf` set is read as the gate reads it, so a `.tf` entry holds the parts the run wrote for every unit, in
    path order, and a report is a codebase root-set file keyed by its name.
    """
    result = run_script(CONVERTER, str(FIXTURES_DIR / fixture), "--output-dir", str(out_dir))
    assert result.returncode == 0, result.stdout + result.stderr
    tf = tf_files(out_dir)
    files = {}
    for name in sorted({Path(key).name for key in tf}):
        files[name] = "".join(tf[key] for key in sorted(tf) if Path(key).name == name)
    for path in sorted(Path(out_dir).iterdir()):
        if path.is_file():
            files[path.name] = path.read_text(encoding="utf-8")
    return files


def _printed_level(block, path: str) -> dict:
    """The keys the run printed for one level, read the way the gate rule reads them."""
    fields = import_blocks.fields_at(block.body)
    level = _container_of(path)
    for part in path[len(level) :].split("/"):
        if not part:
            continue
        shape = resource_mapping.PROFILE_TABLE.row(level)["fields"][part]
        value = fields[part]
        if shape == "string_list":
            fields = import_blocks.fields_at(import_blocks.container_body(import_blocks.elements_of(value)[0]))
        else:
            fields = import_blocks.fields_at(import_blocks.container_body(value))
        level = f"{level}/{part}"
    return fields


def _findings(path: str, body: str) -> list:
    """One profile block written by hand, read by the gate rule.

    The rule reads the file text, so a test that pins a finding states the block the gate reads: the field at the
    block's own level, and the closing brace at column 0.
    """
    return sanity_checks.check_profile_blocks(
        {OUTPUT_FILE: f'resource "{resource_mapping.PROFILE_TYPES[_container_of(path)]}" "{LOCAL}" {{\n{body}}}\n'}
    )


def _detail(path: str, text: str) -> str:
    """A finding as the rule states it: the block address, then the level, then the field."""
    return f"profile {resource_mapping.PROFILE_TYPES[_container_of(path)]}.{LOCAL} {path} {text}"


def _printed_blocks(tf: dict) -> dict:
    """The profile blocks a run wrote, keyed by the entry name the block prints."""
    return {
        import_blocks.fields_at(block.body).get("name", "").strip('"'): block
        for block in sanity_checks.blocks(tf, ("resource",))
        if block.rtype in set(resource_mapping.PROFILE_TYPES.values())
    }


def _report_lines(report: str) -> list:
    """The per-entry report lines that name a profile entry.

    A run also writes a line for the template that holds an entry, so the pin keeps the lines that name one of the
    container paths the table states.
    """
    return [
        line
        for line in report.split("\n")
        if line.strip().startswith("line ")
        and "<source line>" not in line
        and any(f"{path}/" in line for path in resource_mapping.PROFILE_PATHS)
    ]


def _constants(source: str) -> set:
    """The string constants in one source, so a pin can check what a rule or a method states."""
    return {
        node.value
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    }


def _rule_source() -> str:
    """The rule's own source, so a pin can read what it states."""
    return textwrap.dedent(inspect.getsource(sanity_checks.check_profile_blocks))


def _block_fields(text: str) -> dict:
    """The fields at one block's own level, through the one field reader."""
    return import_blocks.fields_at(text[text.index("{\n") + 1 : text.rindex("}\n")])


def _field_value(level: str, field: str, indent: int) -> str:
    """One field value written as the shape its row states, so the choice finding is the only finding.

    A choice level must state the one key its row selects, so an alternative that is a level is written with one
    key when that level is a choice row too. A choice row's own fields are its alternatives, so an alternative
    written here is the value the row states for it: the empty object for an alternative the input states by
    presence, and the fields for an alternative the table states as a level. An alternative the row does not name
    is written as the empty object, because no shape word states it, which is the case the second wording of the
    choice rule reads. An element inside a `[` container states the name rule 4 asks for.
    """
    row = _row(level)
    word = row["fields"].get(field)
    if word is None:
        return "{}"
    pad = " " * (indent + 2)
    child = resource_mapping.PROFILE_TABLE.row(f"{level}/{field}")
    if word == "one_of" and child is not None and child["selects"]:
        key = sorted(child["selects"])[0]
        return "{\n" + pad + f"{key} = " + _field_value(f"{level}/{field}", key, indent + 2) + "\n" + " " * indent + "}"
    if word in ("object", "block", "one_of"):
        if child is not None and child["fields"]:
            inner = "".join(
                f"{pad}{f} = {_field_value(f'{level}/{field}', f, indent + 2)}\n" for f in sorted(child["fields"])
            )
            return "{\n" + inner + " " * indent + "}"
        return "{}"
    if word == "string":
        return '"v"'
    if word == "number":
        return "1"
    if word == "bool":
        return "true"
    if word == "member_list":
        return '[ "x" ]'
    if word == "string_list":
        inner = "".join(
            f"{' ' * (indent + 4)}{f} = {_field_value(f'{level}/{field}', f, indent + 4)}\n"
            for f in sorted(child["fields"])
            if f != "name"
        )
        return (
            "[\n"
            + " " * (indent + 2)
            + "{\n"
            + " " * (indent + 4)
            + 'name = "e1"\n'
            + inner
            + " " * (indent + 4)
            + "}\n"
            + " " * indent
            + "]"
        )
    return "{}"


def _choice_block_body(path: str, keys: tuple) -> str:
    """A hand-written profile block body that states `keys` at the level `path` names (F15.2).

    Each level is written at its own indent, which is the one rule `fields_at` reads, so the block can trip the
    choice finding at `path` and nothing else.
    """
    container = _container_of(path)

    def write(level: str, parts: list, indent: int) -> str:
        pad = " " * indent
        if not parts:
            return "".join(f"{pad}{key} = {_field_value(level, key, indent)}\n" for key in keys)
        part = parts[0]
        shape = _row(level)["fields"][part]
        body = write(f"{level}/{part}", parts[1:], indent + (4 if shape == "string_list" else 2))
        if shape == "string_list":
            return (
                f'{pad}{part} = [\n{" " * (indent + 2)}{{\n{" " * (indent + 4)}name = "e1"\n'
                f"{body}{' ' * (indent + 4)}}}\n{pad}]\n"
            )
        return f"{pad}{part} = {{\n{body}{pad}}}\n"

    return write(container, [p for p in path[len(container) :].split("/") if p], 2)


def _schema_level(node: dict) -> str:
    """What the schema states for one attribute: a leaf type, or a nesting mode.

    The provider declares a level with no `nesting_mode` as a single-nested block, which is the same word the
    table states for a level the converter prints as one object.
    """
    nested = node.get("nested_type")
    if nested is None:
        declared = node.get("type")
        return "list" if isinstance(declared, list) else declared
    return nested.get("nesting_mode", "single")


def _schema_node(provider_schema: dict, path: str) -> dict:
    """The provider schema attribute the table path names, walked from the container's own block.

    The entry row is the resource block, so it is read as a level through the same rule: the block is the
    `nested_type` of the level the entry row names, and every deeper row is an attribute of the level above it.
    """
    node = {"nested_type": provider_schema[resource_mapping.PROFILE_TYPES[_container_of(path)]]["block"]}
    for part in path[len(_container_of(path)) :].split("/"):
        if part:
            node = node["nested_type"]["attributes"][part]
    return node


# --- 1. the table against the live provider schema ---------------------------


def test_the_profile_table_is_the_measured_provider_shape(provider_schema):
    """Every profile row, field and shape word is a fact the provider declares for the pinned provider.

    A row that states `selects` states an exactly-one choice as data, and the schema states no word for it: it
    declares every alternative as an optional attribute of a `single` level, so the shape word for a profile
    choice row keeps the word a level whose whole value is the choice has, and the choice is a rule the gate reads
    from `selects`. Each value `selects` names is a field the row states, and each key is what the reader looks up:
    the element name the table's `-` rule produces for the provider name where the export states the choice as an
    element, and the provider name itself where the export states it as the element's text. `sensitive` is empty for
    every row, because no profile field is marked sensitive: so `VALUE_VARIABLES` gains no row for a profile field.
    """
    for path, row in sorted(resource_mapping.PROFILE_SHAPE.items()):
        node = _schema_node(provider_schema, path)
        word = resource_mapping.SHAPE_TO_SCHEMA.get(row["shape"], row["shape"])
        assert _schema_level(node) == word, (path, row["shape"], _schema_level(node))
        attributes = node["nested_type"].get("attributes", {})
        assert set(row["fields"]) <= set(attributes), (path, row["fields"])
        for field, shape_word in row["fields"].items():
            assert _schema_level(attributes[field]) == resource_mapping.SHAPE_TO_SCHEMA.get(shape_word, shape_word), (
                path,
                field,
                shape_word,
            )
        for key, value in row["selects"].items():
            assert value in row["fields"], (path, key, row["fields"])
            assert attributes[value].get("optional"), (path, value)
            if path in ELEMENT_CHOICE:
                assert key == value.replace("_", "-"), (path, key, value)
            else:
                assert key == value, (path, key, value)
        assert row["sensitive"] == frozenset(), (path, row["sensitive"])


def test_the_row_scope_is_the_decision_acceptance_states():
    """The seven entry rows are the seven containers, and every row hangs under one of them.

    A profile row states a level the converter prints, so every row is a level the parse reaches through the
    table. The entry row is the object one block prints, and the entry name is the field the row reads for it. The
    choice rows state their alternatives as their own fields, so the choice is the whole value for a row whose
    fields are all alternatives, which is the case the walk can enter; a row that states the entry name or another
    field beside its alternatives keeps the level word, which is the same reading `PROTOCOL_SHAPE` has for
    `protocol/ospfv3/auth_profile`, so `flood/tcp_syn` states `object` and `scan_white_list` states `string_list`.
    """
    for path in resource_mapping.PROFILE_PATHS:
        row = _row(path)
        # The entry is the object one block prints, and the entry name is the field the row reads for it.
        assert row["shape"] == "object", path
        assert row["fields"].get("name") == "string", path

    for path, row in sorted(resource_mapping.PROFILE_SHAPE.items()):
        assert _container_of(path) in set(resource_mapping.PROFILE_PATHS), (path, _container_of(path))
        assert resource_mapping.PROFILE_TABLE.field_name(path) == path.rsplit("/", 1)[-1], path
        for shape_word in row["fields"].values():
            assert shape_word in resource_mapping.SHAPE_WORDS, (path, shape_word)
        # An element inside a `[` container is an entry, so its row states the name rule 4 reads.
        if row["shape"] == "string_list":
            assert row["fields"].get("name") == "string", path
        # A choice row states its alternatives as its own fields. The whole value is the choice only when the row
        # states nothing else, so a subset choice keeps the level word it already has.
        if row["selects"]:
            alternatives = set(row["selects"].values())
            assert alternatives <= set(row["fields"]), (path, row["fields"], row["selects"])
            assert (alternatives == set(row["fields"])) == (row["shape"] == "one_of"), (path, row["shape"])
        # A `one_of` row states a choice.
        if row["shape"] == "one_of":
            assert row["selects"], (path, row["selects"])
        # The spelling rule is the only difference between a key and the field it selects, so the table gained no
        # exception map for the seventh container.
        for key, value in row["selects"].items():
            assert key in (value, value.replace("_", "-")), (path, key, value)

    # Every profile row that states the entry name states it at the front, which is why the print order cannot be
    # told from the name-first sort on content: that rule is held by the print-site pin, not by a run.
    named = [row for row in resource_mapping.PROFILE_SHAPE.values() if "name" in row["fields"]]
    assert named, "the entry rows and the entry-list rows state the name rule 4 reads"
    assert all(list(row["fields"]).index("name") == 0 for row in named)


def test_the_choice_rows_are_the_levels_the_provider_reads_as_exactly_one(provider_schema):
    """F15.2 and F16.1: the profile rows that state `selects` are the choice rows the measurement names, and no others.

    Measured with `terraform validate` (provider 2.0.15, Terraform 1.16.2): the six rows measured on 2026-11-30 and
    the four rows measured on 2026-12-01 each refuse more than one of its alternatives and also refuse none, so the
    provider reads the level as exactly one. `selects` is the one place any table states a choice, so a rule that
    read "a choice stated as fields" would need to say which fields form it, which is a second place that states it.
    Each mapping is the identity for the rows the export states as the element's text, because pango reads a profile
    choice as a string there, and the `-` spelling of the provider name for the rows it states as an element under
    the level, because the reader looks up the element name the table's one spelling rule produces. So the profile
    table gained no exception map and no shape word changed.

    Measured 2026-12-01: no level under the seventh container reads as a choice besides these four. The `operator`
    level answers `Invalid Path Expression for Schema` on both readings, so it keeps an empty `selects`, and the
    levels under it could not be measured inside a `[` entry at a 240 s limit.
    """
    measured = sorted(CHOICE_ROWS)
    assert sorted(p for p, row in resource_mapping.PROFILE_SHAPE.items() if row["selects"]) == measured
    # The rows read through the text branch are the six the six containers have plus `scan_white_list`, whose
    # alternatives are fields the entry states as text; the three below are read through the child branch.
    assert sorted(ELEMENT_CHOICE) == sorted(
        p
        for p in measured
        if p.startswith("zone-protection-profile") and p != "zone-protection-profile/scan_white_list"
    )
    for path, keys in sorted(CHOICE_ROWS.items()):
        row = _row(path)
        expected = {key: key.replace("-", "_") if path in ELEMENT_CHOICE else key for key in keys}
        assert row["selects"] == expected, (path, row["selects"])
        assert sorted(row["selects"]) == sorted(keys), (path, row["selects"])
        attributes = _schema_node(provider_schema, path)["nested_type"].get("attributes", {})
        for key in row["selects"]:
            value = row["selects"][key]
            assert value in row["fields"] and attributes[value].get("optional"), (path, key, value)
        # The choice is the whole value only for a row whose fields are all alternatives; the two subset rows keep
        # the level word the schema states for them.
        whole = set(row["selects"].values()) == set(row["fields"])
        assert whole == (row["shape"] == "one_of"), (path, row["shape"], row["fields"])
    # The words that carry a choice are the ones the readers already had, so the shape rules are unchanged.
    assert resource_mapping.SHAPE_TO_SCHEMA.get("one_of") == "single", resource_mapping.SHAPE_TO_SCHEMA
    assert sanity_checks.SHAPE_READS_AS.get("one_of") == "object", sanity_checks.SHAPE_READS_AS
    assert "one_of" in sanity_checks.SHAPE_LEVELS, sanity_checks.SHAPE_LEVELS


# --- 2. the tables that name the seven containers -------------------------------


def test_the_seven_container_rows_name_the_provider_types():
    """`CONTAINER_TABLE` holds one emitted row per container, and the row note names the provider type.

    `PROFILE_TYPES` is the same fact the row note states, so it is a lookup the emitter and the gate read and not
    a second decision: the pin compares the two. A profile entry is a section entry, so the scan measures it
    against its own row.
    """
    rows = [row for row in container_coverage.CONTAINER_TABLE if row.method == "parse_security_profiles"]
    assert sorted(row.path for row in rows) == sorted(resource_mapping.PROFILE_PATHS), [row.path for row in rows]
    for row in rows:
        assert row.destination == "emitted", row
        assert row.read_via == "pattern", row
        assert row.level == "section", row
        assert re.findall(r"panos_[a-z0-9_]+", row.note) == [resource_mapping.PROFILE_TYPES[row.path]], row
        # The row path is the entry row of the shape table, read through `PROFILE_TYPES` the other way.
        assert resource_mapping.profile_path(resource_mapping.PROFILE_TYPES[row.path]) == row.path, row.path
        assert entry_coverage.covering_row(row.path) is row, row.path


def test_the_matrix_rows_are_the_entry_rows():
    """The seven matrix rows read the same seven containers, and their properties are the entry row's fields.

    The emitter prints the fields the entry row declares, so the properties the scan measures are that row's
    fields without the entry name (F4.4 scan scope). The file the row names is the one file the emitter writes for
    the run, and the placement is the shape the pinned data source declares for a profile type.
    """
    profile_types = set(resource_mapping.PROFILE_TYPES.values())
    rows = [row for row in resource_mapping.COVERAGE_MATRIX if row["resource"] in profile_types]
    assert sorted(row["resource"] for row in rows) == sorted(resource_mapping.PROFILE_TYPES.values()), rows
    for row in rows:
        path = resource_mapping.profile_path(row["resource"])
        assert row["xml_element"] == f"{path}/entry", (row["resource"], row["xml_element"])
        assert row["fixture"] == "kitchen_sink.xml", row
        assert row["output_file"] == OUTPUT_FILE, row
        assert row["emitter"] == ("generate_security_profiles",), row
        assert sorted(row["properties"]) == sorted(field for field in _row(path)["fields"] if field != "name"), (
            path,
            row["properties"],
        )
        assert row["resource"] in resource_mapping.EMITTED_TYPES, row
        assert row["xml_name"] == ENTRIES[path], (path, row["xml_name"])
        # The placement key a run prints for an entry is a key the `LOCATION_SCHEMA` row states for its type. Six
        # types declare a `shared` sub-block; `panos_zone_protection_profile` declares none, so the run can only
        # print the placeholder for an entry in the shared section, which is why the fixture grounds that container
        # with an entry inside a template.
        placement = resource_mapping.LOCATION_SCHEMA[row["resource"]]
        if row["resource"] == resource_mapping.PROFILE_TYPES["zone-protection-profile"]:
            assert "shared" not in placement and "template" in placement, row
        else:
            assert "shared" in placement, row
        # The scan reads an entry through the matrix row, so the row must cover the container it names.
        assert entry_coverage.matrix_row_for(path) is row, path


# --- 3. the parse read --------------------------------------------------------


def test_the_parse_method_states_no_path_of_its_own(converter_module):
    """The parse method reads the seven container paths through the table, so it states no path of its own
    (F7.1 rule, `docs/ARCHITECTURE.md` §4.9).

    `PROFILE_PATHS` is the one statement of the seven paths, so a path written as a string constant inside the method
    would be a second shape owner. The two words the method states are the ones the walk must name: `name`, the
    attribute the mark is read from, and `report`, the destination an entry the choice rule cannot state takes.
    `name` is a field of every entry row, so it is the one field name the method states, and it is stated as the
    name attribute, not as a field the method reads through the table.
    """
    method = converter_module.PanoramaParser.parse_security_profiles
    text = inspect.getsource(method)
    constants = _constants(textwrap.dedent(text))
    assert "resource_mapping.PROFILE_PATHS" in text, "the method reads the paths through the table"
    stated = {value for value in constants if value.startswith("profiles/")}
    assert stated == set(), (stated, "the method states no path of its own")
    words = {value for value in constants if "/" not in value and " " not in value and "\n" not in value}
    assert words == {"name", "report"}, constants
    # The walk names the two shapes it reads, and the path the walk reads is the table's.
    assert {".//", "./entry"} <= constants, constants
    fields = {field for row in resource_mapping.PROFILE_TABLE.rows.values() for field in row["fields"]}
    assert constants & fields == {"name"}, constants & fields


def test_the_parse_reads_the_paths_the_table_states(converter_module, xml_input_module):
    """The container keys the parse returns are `PROFILE_PATHS`, in the order the table states them (F7.1 rule).

    The return order is what `tests/test_multi_vsys_location.py` reads, so the order the method answers is the
    order the one statement of the seven paths states, not an order the method wrote of its own. The list the method
    returns is the list the print reads, so an entry the choice rule refused is not in it, which the pin below
    reads from the same marks.
    """
    source = xml_input_module.parse_xml(FIXTURES_DIR / FIXTURE)
    parser = converter_module.PanoramaParser(source)
    containers = parser.parse_security_profiles()
    assert list(containers) == list(resource_mapping.PROFILE_PATHS), list(containers)
    assert set(containers) == set(resource_mapping.PROFILE_PATHS), sorted(containers)
    for path, entries in sorted(_fixture_entries(source).items()):
        kept = sorted(record["name"] for record in containers[path])
        refused = sorted(
            entry.get("name")
            for entry in entries
            if parser.ledger.mark_for(entry) and parser.ledger.mark_for(entry)["detail"]
        )
        assert kept == sorted(entry.get("name") for entry in entries if entry.get("name") not in refused), (
            path,
            kept,
            refused,
        )


def test_the_parse_marks_every_entry_it_reads(converter_module, xml_input_module):
    """One mark per entry, each carrying the five scope facts and its entry row's properties (F4.3 rule 1).

    The entry sits in the shared section, so the mark holds the scope facts the emitter reads to choose the
    sub-block, and the recorded object holds every field the entry row states, empty where the input states none.
    `captured_fields` is the scan's view of that object: the fields that hold a value, because a field the parse
    stored empty is not a property an output read (F4.3 rule 3).
    """
    source = xml_input_module.parse_xml(FIXTURES_DIR / FIXTURE)
    parser = converter_module.PanoramaParser(source)
    parser.parse_security_profiles()
    table = resource_mapping.PROFILE_TABLE
    for path, entries in sorted(_fixture_entries(source).items()):
        for entry in entries:
            name = entry.get("name")
            mark = parser.ledger.mark_for(entry)
            assert mark is not None, name
            row = table.row(path)
            assert set(container_coverage.SCOPE_FACT_KEYS) <= set(mark["captured"]), name
            assert set(mark["captured"]) == (
                set(row["fields"]) | set(container_coverage.SCOPE_FACT_KEYS) | {entry_coverage.NUMBER_TEXT_NOT_READ}
            ), (path, name, sorted(mark["captured"]))
            stated = set(_stated(path, entry))
            captured = set(parser.ledger.captured_fields(mark))
            empty = {field for field in stated if mark["captured"][field] in entry_coverage.EMPTY_FIELD_VALUES}
            assert captured == stated - empty, (path, name, sorted(captured), sorted(stated), sorted(empty))
            # An entry inside a level whose entries all carry the choice reason is an entry the print cannot show,
            # so the scan measures no property for that level.
            for field in empty:
                inside = entry.find(table.xml_name(field, path)).findall("./entry")
                assert inside and all(parser.ledger.mark_for(child)["detail"] for child in inside), (path, name, field)
            assert entry_coverage.matrix_row_for(path) is not None, name
            assert entry_coverage.covering_row(path).destination == "emitted", name


# --- 4. the emitter print -----------------------------------------------------


def test_the_emitter_prints_the_fields_the_entry_row_declares(converter_module, xml_input_module, tmp_path):
    """One block per entry, in the entry row's field order, in the one file the run writes.

    A level the row states as `object` prints as one object, a `string_list` level prints one object per element,
    and the block prints the fields the input states in the order the row states them, because the row order is the
    one order rule (`hcl_value`, `docs/ARCHITECTURE.md` §4.9). `name` is a field of the row, so it prints where the
    row states it. The block prints the fields the parse kept for the entry, so a field the input does not state
    prints nothing, and the entry the choice rule refused prints no block at all. The order rule itself is pinned
    for the filter and certificate print sites by
    `tests/test_filter_containers.py::test_the_print_sites_state_no_second_order_rule`, and the profile print site
    is read below.
    """
    files = _run(FIXTURE, tmp_path)
    tf = tf_files(tmp_path)
    blocks = _printed_blocks(tf)
    table = resource_mapping.PROFILE_TABLE
    source = xml_input_module.parse_xml(FIXTURES_DIR / FIXTURE)
    parser = converter_module.PanoramaParser(source)
    parser.parse_security_profiles()
    for path, entries in sorted(_fixture_entries(source).items()):
        for entry in entries:
            name = entry.get("name")
            mark = parser.ledger.mark_for(entry)
            if mark["detail"]:
                continue
            block = blocks[name]
            # `location` is the placement sub-block, which the shape rule leaves to `location_present`.
            printed = {key: value for key, value in import_blocks.fields_at(block.body).items() if key != "location"}
            assert set(printed) == {"name"} | set(parser.ledger.captured_fields(mark)), (path, name, sorted(printed))
            row_fields = list(table.row(path)["fields"])
            assert list(printed) == [field for field in row_fields if field in printed], (path, list(printed))
            for field, shape_word in table.row(path)["fields"].items():
                if field in printed:
                    reads_as = sanity_checks.SHAPE_READS_AS.get(shape_word, shape_word)
                    assert sanity_checks.value_shape(printed[field]) == reads_as, (path, field, shape_word)
    # The per-entry report is the same mark the parse wrote, so it names the entry and its properties.
    report = files["CONVERSION_REPORT.txt"]
    lines = _report_lines(report)
    assert len(lines) == len(set(ENTRIES.values())), lines
    for path, name in sorted(ENTRIES.items()):
        line = next(line for line in lines if f"{path}/{name}" in line)
        assert resource_mapping.PROFILE_TYPES[path] in line, line
        # The report's own order is `entry_coverage.captured_fields`, which states sorted order, so the line shows
        # the fields the entry states with a value and not the fields the row declares but the input leaves empty.
        captured = line.split("captured: ")[1].split("  property entries:")[0].split(", ")
        entry = next(e for e in _fixture_entries(source)[path] if e.get("name") == name)
        assert captured == sorted(parser.ledger.captured_fields(parser.ledger.mark_for(entry))), (path, captured)


def test_the_profile_print_site_states_no_sort_rule(converter_module):
    """The order rule is `hcl_value`'s, so the profile print site states no sort of its own.

    Every profile row puts the entry name first, so content cannot tell the row order from the name-first sort: the
    print site is the only place this can be read. The fields come from the table through the one walk, so the print
    site states no order and no field name of its own, as the filter and certificate print sites do in
    `tests/test_filter_containers.py::test_the_print_sites_state_no_second_order_rule`.
    """
    text = inspect.getsource(converter_module.TerraformGenerator.generate_security_profiles)
    assert "sorted(" not in text, "the print site states no sort rule"
    assert "_protocol_fields(" in text, "the print reads the row through the table"
    fields = {field for row in resource_mapping.PROFILE_TABLE.rows.values() for field in row["fields"]}
    stated = _constants(textwrap.dedent(text))
    assert stated & fields == {"name"}, (stated & fields, "the only field name the print states is the entry name")
    assert "resource_mapping.PROFILE_PATHS" in text and "resource_mapping.PROFILE_TYPES" in text, text


def test_the_choice_levels_print_the_one_key_selects_names(tmp_path):
    """The print path: each choice level the run reaches prints the one key `selects` names.

    The parse reads the fields the entry states, so the run can only print the one alternative the input states.
    The fixture states every choice row except the spyware exception row, and it states the choice three ways: as the
    element's text, which is the shape a profile entry uses (`<action>drop</action>`), as an element under the level,
    which is the shape the seventh container's `net_inspection` and `flood/tcp_syn` use, and as the field the entry
    states at a `string_list` choice row (`<ipv4>` inside a `scan-white-list` entry). A leaf alternative prints as the
    text itself, because the row states it as a `string` field, an alternative the row states as `block` prints as the
    empty object, and an alternative the row states as a level prints as the fields that element holds. A subset
    choice row also prints the field it states beside the choice, so this pin reads the selected keys only.
    """
    _run(FIXTURE, tmp_path)
    tf = tf_files(tmp_path)
    blocks = _printed_blocks(tf)
    table = resource_mapping.PROFILE_TABLE
    source = xml_input.parse_xml(FIXTURES_DIR / FIXTURE)
    entries = _fixture_entries(source)
    covered = []
    for path in sorted(CHOICE_ROWS):
        for entry in entries[_container_of(path)]:
            node = _entry_level(entry, path)
            if node is None:
                continue
            row = table.row(path)
            selects = row["selects"]
            if row["shape"] == "string_list":
                # `node` is the entry the level holds, so the choice is which alternative field that entry states.
                stated = sorted(key for key in selects if node.find(table.xml_name(key, path)) is not None)
                if not stated:
                    continue
                assert len(stated) == 1, (path, stated)
                value = stated[0]
                key = value
                text = (node.find(table.xml_name(value, path)).text or "").strip()
            else:
                text = (node.text or "").strip()
                # The choice rule takes the element's first child, which is the alternative when the row states
                # nothing beside its alternatives. A subset row can state another field first, so this pin reads the
                # child that names one of the keys the row selects.
                child = next((c for c in node if c.tag in selects), None)
                value = text or (child.tag if child is not None else "")
                if value not in selects:
                    # The entry states an alternative the row does not select, so the choice rule states a reason
                    # for it and the entry prints no block: the case the next pin reads.
                    continue
                key = selects[value]
            covered.append(path)
            assert value in CHOICE_ROWS[path], (path, value)
            assert key in row["fields"], (path, key)
            printed = _printed_level(blocks[entry.get("name")], path)
            chosen = sorted(field for field in printed if field in set(selects.values()))
            assert chosen == [key], (path, entry.get("name"), sorted(printed))
            word = row["fields"][key]
            assert sanity_checks.value_shape(printed[key]) == sanity_checks.SHAPE_READS_AS.get(word, word), (
                path,
                word,
            )
            if word == "string":
                assert printed[key] == f'"{text}"', (path, printed[key])
            elif word == "block":
                assert printed[key] == "{}", (path, printed[key])
            else:
                assert sanity_checks.value_shape(printed[key]) == "object", (path, printed[key])
    assert sorted(set(covered)) == sorted(set(CHOICE_ROWS) - {"profiles/spyware/threat_exception/action"}), covered
    # The choice row the fixture cannot ground with a run is the row whose entry states no selected alternative,
    # which the pin below reads through the record and the gate.
    missing = sorted(set(CHOICE_ROWS) - set(covered))
    assert missing == ["profiles/spyware/threat_exception/action"], missing
    entry = _entry_level(entries["profiles/spyware"][0], missing[0])
    assert entry is not None and (entry.text or "").strip() not in table.row(missing[0])["selects"], missing


def test_an_entry_the_table_cannot_state_prints_no_block(converter_module, xml_input_module, tmp_path):
    """The choice rule's reason, read through the record: an entry that states no key the row selects prints
    nothing, and the reason is held on that entry's own record.

    The fixture's spyware exception entry states an alternative the row does not select, so the mapping cannot name
    a value for it. The entry is marked for the report and is not put in the printed list, the same rule
    `_protocol_entries` states for an entry inside an entry. It is a property level inside a config-object entry,
    so no matrix row covers it, which means the report counts it on the parent row instead of printing a line for
    it, and the parent's block prints no field for the level that holds it.
    """
    files = _run(FIXTURE, tmp_path)
    source = xml_input_module.parse_xml(FIXTURES_DIR / FIXTURE)
    parser = converter_module.PanoramaParser(source)
    parsed = parser.parse_security_profiles()
    path = "profiles/spyware/threat_exception"
    parent = _fixture_entries(source)["profiles/spyware"][0]
    entry = _entry_level(parent, path)
    assert entry is not None, parent.get("name")
    mark = parser.ledger.mark_for(entry)
    assert mark is not None, entry.get("name")
    value = entry.find(resource_mapping.PROFILE_TABLE.xml_name("action", path)).text
    assert mark["detail"] == f"action {value} is not a value PROFILE_SHAPE states", mark
    assert parser.ledger.destination(entry) == "report", mark
    assert not parser.ledger.is_report_entry(entry), "an entry inside an entry has no line of its own"
    # The entry is not in the list the print reads, so the run wrote no block for it.
    assert entry.get("name") not in {record["name"] for record in parsed["profiles/spyware"]}, parsed
    blocks = _printed_blocks(tf_files(tmp_path))
    assert entry.get("name") not in blocks, sorted(blocks)
    printed = {key for key in import_blocks.fields_at(blocks[parent.get("name")].body) if key != "location"}
    assert path.rsplit("/", 1)[-1] not in printed, sorted(printed)
    report = files["CONVERSION_REPORT.txt"]
    lines = _report_lines(report)
    assert len(lines) == len(set(ENTRIES.values())), lines
    assert entry.get("name") not in "\n".join(lines), lines
    line = next(line for line in lines if parent.get("name") in line)
    count = int(line.split("property entries:")[1])
    assert count == parser.ledger.property_entry_count(parent) == len(parent.findall(".//entry")), (parent, count)
    # The property scan reads an entry through the matrix row that covers its section, and no row covers a level
    # inside an entry, so the refused entry is counted on the parent's row instead of getting a line of its own.
    assert entry_coverage.matrix_row_for(path) is None, path
    parent_row = entry_coverage.covering_row("profiles/spyware")
    assert parent_row is not None and parent_row.destination == "emitted", parent_row
    assert (
        entry_coverage.matrix_row_for("profiles/spyware")["resource"]
        == resource_mapping.PROFILE_TYPES["profiles/spyware"]
    )


def test_the_gate_reads_the_run_and_reports_nothing(tmp_path):
    """The blocks the run wrote for the seven containers report no finding, and the report states the check.

    The run's summary is the whole gate, so the pin that reads the fixture's entries also reads the count the run
    reported: no FAIL and no WARN for a fixture that states one alternative per choice level.
    """
    files = _run(FIXTURE, tmp_path)
    assert sanity_checks.check_profile_blocks(tf_files(tmp_path)) == [], tf_files(tmp_path)
    line = next(line for line in files["SANITY_REPORT.txt"].split("\n") if line.startswith("profile_blocks"))
    assert "PASS" in line, files["SANITY_REPORT.txt"]
    assert (
        next(line for line in files["SANITY_REPORT.txt"].split("\n") if line.startswith("Result:"))
        == "Result: PASS (0 FAIL, 0 WARN)"
    ), files["SANITY_REPORT.txt"]
    assert sanity_checks.CHECK_ORDER.index("profile_blocks") == (
        sanity_checks.CHECK_ORDER.index("certificate_blocks") + 1
    ), sanity_checks.CHECK_ORDER


# --- 5. one finding per gate rule ---------------------------------------------


def test_the_rule_reads_the_block_through_the_gate_readers():
    """The rule takes the file text, so a hand-written block is an input the gate reads, and the block it reads is
    the same object the reader gives every other block rule.
    """
    block = (
        f'resource "{resource_mapping.PROFILE_TYPES["profiles/virus"]}" "{LOCAL}" {{\n'
        "  location = { shared = {} }\n"
        '  name = "AV-Default"\n}\n'
    )
    read = sanity_checks.blocks({"security_profiles.tf": block}, ("resource",))
    assert [b.address for b in read] == [f"{resource_mapping.PROFILE_TYPES['profiles/virus']}.{LOCAL}"], read
    assert _block_fields(block)["name"] == '"AV-Default"', block
    body = _rule_source().split("\n", 1)[1]
    assert "blocks(files, " in body and "import_blocks.fields_at(" in body, body
    assert "def " not in body and "re.search" not in body and "re.compile" not in body, (
        "the rule states no reader and no helper of its own"
    )


def test_the_type_row_lookup_is_the_table_read_the_other_way():
    """The rule reads `PROFILE_TYPES` through `profile_path`, so it states no resource type."""
    for path, resource in sorted(resource_mapping.PROFILE_TYPES.items()):
        assert resource_mapping.profile_path(resource) == path, (path, resource)
    assert resource_mapping.profile_path("panos_zone") is None
    rule = _rule_source()
    assert not any(name in rule for name in resource_mapping.PROFILE_TYPES.values()), (
        "the rule states no type of its own"
    )


def test_the_entry_name_is_the_field_the_entry_row_declares():
    """For the profile table the entry name is a field of the entry row, so the gate reads it through rule 4 and
    not through the naming rule: the two agree on `name` for the seven types, and the rule states no field name of
    its own. The only name the rule states is `location`, the sub-block `location_present` owns.
    """
    for resource in sorted(resource_mapping.PROFILE_TYPES.values()):
        assert entry_coverage.name_field(resource) == "name", resource
        path = resource_mapping.profile_path(resource)
        assert _row(path)["fields"].get("name") == "string", (path, _row(path)["fields"])
    rule = _rule_source()
    fields = {field for row in resource_mapping.PROFILE_TABLE.rows.values() for field in row["fields"]}
    stated = _constants(rule)
    assert stated & fields == set(), stated & fields
    assert "location" in stated, "the rule names the sub-block it excludes"


def test_the_gate_refuses_a_field_the_row_does_not_declare():
    """Rule 1, first half: a field the entry row does not declare."""
    path = "profiles/virus"
    good = '  name = "AV-Default"\n  description = "the lab scanner"\n'
    assert _findings(path, good) == [], good
    findings = _findings(path, good + '  made_up = "x"\n')
    assert [f.detail for f in findings] == [_detail(path, "made_up is not a field PROFILE_SHAPE declares")], findings
    assert [f.check for f in findings] == ["profile_blocks"], findings


def test_the_gate_refuses_a_value_read_as_another_shape():
    """Rule 1, second half: a value the reader reads differently from the shape the row states."""
    path = "profiles/file-blocking"
    good = (
        '  name = "FB-Default"\n  description = "the lab filter"\n  rules = [\n'
        '    {\n      name = "rule-1"\n      action = "block file"\n      direction = "both"\n    }\n  ]\n'
    )
    assert _findings(path, good) == [], good
    findings = _findings(path, good.replace("rules = [", 'rules = "rule-1"'))
    assert [f.detail for f in findings] == [_detail(path, "rules is not a string_list value")], findings
    # A `member_list` field reads as a `[` value whose members are values, so the shape word for it is its family
    # word, and a level the table states no row for is the level finding.
    path = "profiles/wildfire-analysis"
    good = (
        '  name = "WF-Default"\n  rules = [\n    {\n      name = "rule-1"\n      analysis = "best"\n'
        '      application = [ "java" ]\n    }\n  ]\n'
    )
    assert _findings(path, good) == [], good
    findings = _findings(path, good.replace('application = [ "java" ]', 'application = "java"'))
    assert [f.detail for f in findings] == [_detail(f"{path}/rules", "application is not a member_list value")], (
        findings
    )
    findings = _findings(
        path,
        '  name = "WF-Default"\n  rules = [\n    {\n      name = "rule-1"\n      made_up = "x"\n    }\n  ]\n',
    )
    detail = _detail(f"{path}/rules", "made_up is not a field PROFILE_SHAPE declares")
    assert [f.detail for f in findings] == [detail], findings
    findings = _findings(path, '  name = "WF-Default"\n  rules = "rule-1"\n')
    assert [f.detail for f in findings] == [_detail(path, "rules is not a string_list value")], findings


def test_the_gate_reads_the_choice_at_the_level_the_walk_enters():
    """Rule 2 for the profile table: the choice a row states as `selects` is read at the level it states (F15.2).

    For a profile block the block's own level is the entry row, which states no choice, so the choice finding can
    only come from a level the walk enters below it. One helper (`_shape_choice_findings`) serves all four tables,
    so the finding wording is the wording F7.12 states, read through the table object. Every measured row is read
    for the number the provider refuses: more than one alternative, and none. A level that states one alternative
    is not a finding, and a key the row does not select is the other wording the same helper states. The keys the
    block writes are the values `selects` states, because the gate reads the key the print wrote, which is the name
    the row selects for the alternative and not the spelling the export states.
    """
    for path in sorted(CHOICE_ROWS):
        alternatives = sorted(_row(path)["selects"].values())
        findings = _findings(path, _choice_block_body(path, alternatives))
        assert [f.detail for f in findings] == [
            _detail(path, f"states {len(alternatives)} keys, which is not the one key PROFILE_SHAPE selects")
        ], (path, findings)
        assert [f.check for f in findings] == ["profile_blocks"], (path, findings)
        findings = _findings(path, _choice_block_body(path, ()))
        assert [f.detail for f in findings] == [
            _detail(path, "states 0 keys, which is not the one key PROFILE_SHAPE selects")
        ], (path, findings)
        for key in alternatives:
            assert _findings(path, _choice_block_body(path, (key,))) == [], (path, key)
    # A key the row states no `selects` entry for is the other half of the same rule, which is the reason the
    # parse holds for the fixture's spyware exception entry.
    path = "profiles/spyware/threat_exception/action"
    findings = _findings(path, _choice_block_body(path, ("forwarding",)))
    assert [f.detail for f in findings] == [_detail(path, "key forwarding is not a key PROFILE_SHAPE selects")], (
        findings
    )
    # The entry row states no choice, so the field rule still reads the block's own fields.
    path = "profiles/virus"
    assert _findings(path, '  name = "AV-Default"\n  decoders = [\n    {\n      name = "default"\n    }\n  ]\n') == []
    findings = _findings(path, '  name = "AV-Default"\n  made_up = {}\n')
    assert [f.detail for f in findings] == [_detail(path, "made_up is not a field PROFILE_SHAPE declares")], findings


def test_the_gate_refuses_an_element_that_states_no_name():
    """Rule 4: an element inside a `[` container is an entry, so it carries the name the row reads for it."""
    path = "profiles/vulnerability"
    good = (
        '  name = "VULN-Default"\n  rules = [\n    {\n      name = "rule-high"\n'
        '      action = {\n        drop = {}\n      }\n      severity = [ "high" ]\n    }\n  ]\n'
    )
    assert _findings(path, good) == [], good
    findings = _findings(path, good.replace('      name = "rule-high"\n', ""))
    assert [f.detail for f in findings] == [_detail(f"{path}/rules", "element states no name")], findings
    # The choice inside the entry is read before the field rule, so an entry that states no name and two
    # alternatives trips the name finding and then the choice finding at the level the choice row states.
    findings = _findings(
        path,
        good.replace('      name = "rule-high"\n', "").replace(
            "action = {\n        drop = {}\n      }",
            "action = {\n        drop = {}\n        alert = {}\n      }",
        ),
    )
    assert [f.detail for f in findings] == [
        _detail(f"{path}/rules", "element states no name"),
        _detail(f"{path}/rules/action", "states 2 keys, which is not the one key PROFILE_SHAPE selects"),
    ], findings
    assert [f.check for f in findings] == ["profile_blocks", "profile_blocks"], findings


def test_the_gate_does_not_read_the_location_sub_block():
    """The placement is the `location_present` rule, so the shape rule reads the block's own fields only."""
    path = "profiles/spyware"
    block = (
        f'resource "{resource_mapping.PROFILE_TYPES[path]}" "{LOCAL}" {{\n'
        '  location = {\n    template = {\n      name = "FW-Template"\n    }\n  }\n'
        '  name = "SPY-Default"\n  description = "the lab scanner"\n}\n'
    )
    assert "location" in _block_fields(block), block
    assert "location" not in _row(path)["fields"], _row(path)["fields"]
    assert sanity_checks.check_profile_blocks({OUTPUT_FILE: block}) == [], block
    # The placement key a run prints for a profile entry is a key the `LOCATION_SCHEMA` row states for its type.
    # The seventh type declares no `shared` sub-block, so the key its entry's block prints is the template
    # placeholder, which is the case the golden case holds.
    for resource in sorted(resource_mapping.PROFILE_TYPES.values()):
        if resource == resource_mapping.PROFILE_TYPES["zone-protection-profile"]:
            assert "template" in resource_mapping.LOCATION_SCHEMA[resource], resource
        else:
            assert "shared" in resource_mapping.LOCATION_SCHEMA[resource], resource


def test_a_finding_names_the_file_and_the_line_the_reader_read(tmp_path):
    """A finding names the unit directory the file is in, through the reader that keys the `.tf` set.

    The fixture holds one entry for each of the seven containers, so the run wrote one profile file per unit the
    entries land in: the shared unit, and the unit the template that holds the seventh entry gets. A profile type
    that declares no `shared` sub-block places its shared entry in the placeholder unit, which is the case the pin
    below reads, so the profile file set is two files for seven entries.
    """
    _run(FIXTURE, tmp_path)
    tf = tf_files(tmp_path)
    written = sorted(key for key in tf if Path(key).name == OUTPUT_FILE)
    assert len(written) == 2, written
    bad = {
        key: value.replace("\n}\n", '\n  made_up = "x"\n}\n')
        for key, value in tf.items()
        if Path(key).name == OUTPUT_FILE
    }
    findings = sanity_checks.check_profile_blocks(bad)
    assert len(findings) == len(set(ENTRIES.values())), findings
    assert {Path(finding.file).parent.name for finding in findings} == {Path(key).parent.name for key in written}
    read = sorted(sanity_checks.blocks(bad, ("resource",)), key=lambda b: (b.file, b.line))
    assert [f.line for f in findings] == [b.line for b in read], findings
    assert [f.file for f in findings] == [b.file for b in read], findings
    assert [f.check for f in findings] == ["profile_blocks"] * len(findings), findings
    assert [f.severity for f in findings] == ["FAIL"] * len(findings), findings


def test_the_field_names_reach_the_element_names_through_the_one_rule(converter_module, xml_input_module, tmp_path):
    """The profile table states no exception map, so the `-` rule is the whole spelling rule for a profile field.

    `xml_name` is the one rule that turns a table name into the tag the input spells, and the profile table gained
    no row, because every profile field spells with the `-` rule. The ground is the fixture and a real run: for
    every field the fixture states, the element the entry holds is the name the rule produces, and the block the run
    wrote for that entry prints the name the row declares and not the spelling the input states. `terraform
    validate` accepts the output the run wrote, so the names the row declares are the names the pinned provider
    accepts.
    """
    table = resource_mapping.PROFILE_TABLE
    assert table.exceptions == {}, table.exceptions
    for path, row in sorted(table.rows.items()):
        for field in row["fields"]:
            assert table.xml_name(field, path) == field.replace("_", "-"), (path, field)
    source = xml_input_module.parse_xml(FIXTURES_DIR / FIXTURE)
    entries = _fixture_entries(source)
    for path, fixture_entries in sorted(entries.items()):
        for entry in fixture_entries:
            for field in _stated(path, entry):
                element = entry.find(table.xml_name(field, path))
                assert element is not None and element.tag == table.xml_name(field, path), (path, field)
    if TERRAFORM is None:
        pytest.skip("terraform binary not found (the CI terraform-gate job provides it)")
    _run(FIXTURE, tmp_path)
    units = sanity_checks.unit_directories(tmp_path)
    assert units, "the run wrote no unit directory"
    for unit in units:
        check = sanity_checks.check_terraform(tmp_path / unit, TERRAFORM, unit)
        assert check.result == "PASS" and not check.findings, [f.render() for f in check.findings]
    blocks = _printed_blocks(tf_files(tmp_path))
    parser = converter_module.PanoramaParser(source)
    parser.parse_security_profiles()
    read = []
    for path, fixture_entries in sorted(entries.items()):
        for entry in fixture_entries:
            name = entry.get("name")
            if name not in blocks:
                # An entry the choice rule cannot state prints no block, so the run printed no name for it.
                continue
            printed = import_blocks.fields_at(blocks[name].body)
            # The run prints the fields the parse kept, so a level the input leaves empty prints no key, and the
            # key the run prints is the name the row declares, not the spelling the input states.
            kept = set(parser.ledger.captured_fields(parser.ledger.mark_for(entry)))
            assert kept <= set(_stated(path, entry)), (path, name, sorted(kept))
            for field in sorted(kept):
                assert field in printed, (path, field, sorted(printed))
                # A name the `-` rule changes is where the two sides can disagree, so the pin reads the row name
                # on those fields and the input spelling is not a key the run printed.
                if table.xml_name(field, path) != field:
                    assert table.xml_name(field, path) not in printed, (path, field, sorted(printed))
                    read.append((path, field))
    # The rule is read on names it changes, so the pin reports the names it could read.
    assert read, "the fixture must state a field name the `-` rule changes"


def test_the_golden_case_holds_a_real_run_for_the_seven_containers():
    """The corpus case for the seven containers is a real run, so a table change moves the goldens with it.

    The kitchen-sink case holds one entry for each of the seven containers, so the property scan scope, the per-entry
    report and the `.tf` goldens move together for the same table. That case states no choice, so a table change
    that moved a choice row moved no golden line: the choice print is held by the run pin and the gate pin above,
    not by the golden. The seventh entry is the one the run places in the placeholder unit, because its type declares
    no `shared` sub-block, so its golden line is the record of that placement.
    """
    golden = sorted((GOLDEN_DIR / "kitchen_sink").rglob(OUTPUT_FILE))
    assert golden, "no golden .tf for the profile case"
    text = "\n".join(path.read_text(encoding="utf-8") for path in golden)
    for resource in sorted(resource_mapping.PROFILE_TYPES.values()):
        assert f'resource "{resource}"' in text, resource
    for name in sorted(ENTRIES.values()):
        assert name in text, name
    for field in sorted({p.rsplit("/", 1)[-1] for p in CHOICE_ROWS}):
        assert f"{field} = {{" not in text, (field, text)
