"""The log forwarding container as output.

`resource_mapping.LOG_FORWARDING_SHAPE` is the one table that states the shape of the log forwarding container: the
fifth shape table, in `src/`, with the same row shape the other four use. The parse method
(`PanoramaParser.parse_log_settings`), the print (`TerraformGenerator.generate_log_forwarding_profiles`, which reads
the row through `_protocol_fields` and `_protocol_print`), the gate rule (`sanity_checks.check_log_forwarding_blocks`)
and these tests read the same table through `resource_mapping.LOG_FORWARDING_TABLE`, so no second table names a log
forwarding shape. The one-shape-owner rule for the five tables is pinned in `tests/test_protocol_object.py`.

Pins:

- the table against the live provider schema: one row per level the converter prints, the field names the provider
  declares, and the shape word for each field; `sensitive` is empty for every row, so `VALUE_VARIABLES` gains no row
  for a log forwarding field;
- the row scope: the one entry row is the container element, every row hangs under it, `localhost` and `panorama` are
  `block` fields of the `registration` row with no row standing under them, and the entry name is the field the entry
  row declares;
- the two choice rows are the levels `terraform validate` reads as exactly one, each mapping is the identity for the
  spelling the reader looks up, and the choice is the whole value for both rows;
- the `-` spelling rule reaches the element name for every field name the table states, so the table holds no
  exception map;
- the `CONTAINER_TABLE` row, the `COVERAGE_MATRIX` row, `EMITTED_TYPES` and `LOCATION_SCHEMA`, with
  `LOG_FORWARDING_TYPES` pinned against the container row note so the decision has one owner;
- the table object as the route the owners read: the name, the word, the rule name and the root are the four facts the
  readers take, and the object holds the same rows as the table;
- the parse read: the method reads the one path through the table and states no path of its own, and one mark per
  entry carries the five scope facts and the row's fields;
- the print: one block per entry in the file the matrix row names, in the entry row's order, each choice level
  printing the one key `selects` names, and an entry inside an entry list that states no key the choice selects
  printing no entry;
- the golden case for the container;
- the gate rule: the two readers it shares with the other shape rules, the resource type read through the lookup,
  the entry name as the field the entry row declares, the placement sub-block it does not read, each finding it can
  report, the two findings this table cannot reach, and the `CHECK_ORDER` position after `profile_blocks`.
"""

import ast
import inspect
import re
import textwrap
from pathlib import Path

import container_coverage
import entry_coverage
import import_blocks
import resource_mapping
import sanity_checks
import xml_input
from conftest import FIXTURES_DIR, GOLDEN_DIR, run_script, tf_files

CONVERTER = "panorama_to_terraform.py"
FIXTURE = "log_settings.xml"
OUTPUT_FILE = "log_forwarding_profiles.tf"
LOCAL = "log_forwarding_00000000"

# The one entry row, read through the table rather than written here. Every deeper row hangs under it.
ENTRY_PATH = resource_mapping.LOG_FORWARDING_PATHS[0]
ENTRY = "Log-To-SIEM"
MATCH_PATH = f"{ENTRY_PATH}/match_list"
ACTION_PATH = f"{MATCH_PATH}/actions"

# The two levels `terraform validate` (provider 2.0.15, Terraform 1.16.2, measured 2026-12-04) reads as exactly one.
# Each is written as the table names it, and each name is a field of the row that states the choice. Both rows refuse
# more than one alternative and both refuse none, so both state `selects`, and the choice is the whole value for
# each: no row states a field beside its alternatives. Both are read through the child branch, because the export
# states the choice as an element under the level, so the key is the `-` spelling the table's one rule produces, and
# for these names the spelling and the provider name are the same string.
CHOICE_ROWS = {
    f"{ACTION_PATH}/type": ("integration", "tagging"),
    f"{ACTION_PATH}/type/tagging/registration": ("localhost", "panorama", "remote"),
}

# The two choice rows, named so a gate pin can state the level the walk enters.
TYPE_PATH = f"{ACTION_PATH}/type"
REGISTRATION_PATH = f"{ACTION_PATH}/type/tagging/registration"


def _row(path: str) -> dict:
    """One row of the shape table, read through the table object the reader uses."""
    row = resource_mapping.LOG_FORWARDING_TABLE.row(path)
    assert row is not None, path
    return row


def _element_path(path: str) -> str:
    """The element chain the table names for one row, built through the spelling rule.

    A table path is written with the provider names and the input spells them with `-`, so the fixture is read
    through `xml_name` rather than through a chain the module wrote.
    """
    table = resource_mapping.LOG_FORWARDING_TABLE
    parts = path.split("/")
    chain = [parts[0]]
    for part in parts[1:]:
        chain.append(table.xml_name(part, "/".join(chain)))
    return "/".join(chain)


def _fixture_entries(source=None) -> dict:
    """The fixture entries for each row that holds entries, in the order the fixture holds them.

    `source` is the tree a pin already parsed, so a pin that reads the ledger's marks reads the same elements it
    marked. The entry row holds the entries one block prints, and every deeper level is inside that entry, so each
    level is read from the entry the row above it names rather than from the container element.
    """
    table = resource_mapping.LOG_FORWARDING_TABLE
    if source is None:
        source = xml_input.parse_xml(FIXTURES_DIR / FIXTURE)
    held = {}
    for entry in source.root.findall(f".//{_element_path(ENTRY_PATH)}/entry"):
        held.setdefault(ENTRY_PATH, []).append(entry)
        for path, row in sorted(resource_mapping.LOG_FORWARDING_SHAPE.items()):
            if path == ENTRY_PATH or row["shape"] != "string_list":
                continue
            node = entry
            level = ENTRY_PATH
            for part in path[len(ENTRY_PATH) :].split("/"):
                if not part:
                    continue
                node = node.find(table.xml_name(part, level))
                if node is None:
                    break
                level = f"{level}/{part}"
            else:
                held.setdefault(path, []).extend(node.findall("./entry"))
    return held


def _entry_level(entry, path: str):
    """The element the entry holds at the level `path` names, read through the table's spelling rule.

    None when the entry does not state the level, so a pin can tell which fixture entry carries which choice. The
    walk takes the level it is reading as the key for the spelling rule, which is the key the parse takes, and it
    follows the same rule the parse follows for a `string_list` field: the entries it holds are its own children
    (F7.6), so the next part is read from the entry inside the element the field names.
    """
    table = resource_mapping.LOG_FORWARDING_TABLE
    node = entry
    level = ENTRY_PATH
    for part in path[len(ENTRY_PATH) :].split("/"):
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
    """The row's fields this entry states in the input, without the entry name.

    `xml_name` is the one rule that turns a table word into the element the input spells, so the fixture states a
    field when it holds the element that rule names for it.
    """
    table = resource_mapping.LOG_FORWARDING_TABLE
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
    path = Path(fixture)
    if not path.is_absolute():
        path = FIXTURES_DIR / path
    result = run_script(CONVERTER, str(path), "--output-dir", str(out_dir))
    assert result.returncode == 0, result.stdout + result.stderr
    tf = tf_files(out_dir)
    files = {}
    for name in sorted({Path(key).name for key in tf}):
        files[name] = "".join(tf[key] for key in sorted(tf) if Path(key).name == name)
    for file in sorted(Path(out_dir).iterdir()):
        if file.is_file():
            files[file.name] = file.read_text(encoding="utf-8")
    return files


def _printed_level(block, path: str) -> dict:
    """The keys the run printed for one level, read the way the gate rule reads them."""
    table = resource_mapping.LOG_FORWARDING_TABLE
    fields = import_blocks.fields_at(block.body)
    level = ENTRY_PATH
    for part in path[len(ENTRY_PATH) :].split("/"):
        if not part:
            continue
        shape = table.row(level)["fields"][part]
        value = fields[part]
        if shape == "string_list":
            fields = import_blocks.fields_at(import_blocks.container_body(import_blocks.elements_of(value)[0]))
        else:
            fields = import_blocks.fields_at(import_blocks.container_body(value))
        level = f"{level}/{part}"
    return fields


def _printed_blocks(tf: dict) -> dict:
    """The log forwarding blocks a run wrote, keyed by the entry name the block prints."""
    return {
        import_blocks.fields_at(block.body).get("name", "").strip('"'): block
        for block in sanity_checks.blocks(tf, ("resource",))
        if block.rtype == resource_mapping.LOG_FORWARDING_TYPES[ENTRY_PATH]
    }


def _block_fields(block) -> dict:
    """The fields at the block's own level, without the placement sub-block."""
    return {key: value for key, value in import_blocks.fields_at(block.body).items() if key != "location"}


def _findings(body: str) -> list:
    """One log forwarding block written by hand, read by the gate rule.

    The rule reads the file text, so a pin that holds a finding states the block the gate reads: the fields at the
    block's own level, and the closing brace at column 0.
    """
    return sanity_checks.check_log_forwarding_blocks(
        {OUTPUT_FILE: f'resource "{resource_mapping.LOG_FORWARDING_TYPES[ENTRY_PATH]}" "{LOCAL}" {{\n{body}}}\n'}
    )


def _detail(level: str, text: str) -> str:
    """A finding as the rule states it: the block address, then the level, then the field.

    The address names the type through `LOG_FORWARDING_TYPES`, so the pin states no resource type of its own.
    """
    return f"log forwarding {resource_mapping.LOG_FORWARDING_TYPES[ENTRY_PATH]}.{LOCAL} {level} {text}"


def _rule_source() -> str:
    """The rule's own source, so a pin can read what it states."""
    return textwrap.dedent(inspect.getsource(sanity_checks.check_log_forwarding_blocks))


def _report_lines(report: str) -> list:
    """The per-entry report line that names a log forwarding entry.

    A run also writes a line for the template that holds an entry, so the pin keeps the lines that name the path the
    table states.
    """
    return [line for line in report.split("\n") if line.strip().startswith("line ") and f"{ENTRY_PATH}/" in line]


def _constants(source: str) -> set:
    """The string constants in one source, so a pin can check what a rule or a method states."""
    return {
        node.value
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    }


def _schema_node(provider_schema: dict, path: str) -> dict:
    """The provider schema attribute the table path names, walked from the container's own block.

    The entry row is the resource block, so it is read as a level through the same rule: the block is the
    `nested_type` of the level the entry row names, and every deeper row is an attribute of the level above it.
    """
    node = {"nested_type": provider_schema[resource_mapping.LOG_FORWARDING_TYPES[ENTRY_PATH]]["block"]}
    for part in path[len(ENTRY_PATH) :].split("/"):
        if part:
            node = node["nested_type"]["attributes"][part]
    return node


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


# --- 1. the table against the live provider schema ---------------------------


def test_the_log_forwarding_table_is_the_measured_provider_shape(provider_schema):
    """Every log forwarding row, field and shape word is a fact the provider declares for the pinned provider.

    A row that states `selects` states an exactly-one choice as data, and the schema states no word for it: it
    declares every alternative as an optional attribute of a `single` level, so the shape word for a choice row keeps
    the word a level whose whole value is the choice has, and the choice is a rule the gate reads from `selects`.
    Each value `selects` names is a field the row states, and each key is what the reader looks up: the element name
    the table's `-` rule produces, which is the provider name itself for these single-word alternatives. `sensitive`
    is empty for every row, because no field of this type is marked sensitive in the pinned schema for the resource
    or for the data source, so `VALUE_VARIABLES` gains no row for a log forwarding field.
    """
    for path, row in sorted(resource_mapping.LOG_FORWARDING_SHAPE.items()):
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
            assert key == value.replace("_", "-"), (path, key, value)
        assert row["sensitive"] == frozenset(), (path, row["sensitive"])


def test_the_row_scope_is_the_decision_acceptance_states():
    """The one entry row is the container element, and every row hangs under it.

    A log forwarding row states a level the converter prints, so every row is a level the parse reaches through the
    table. The entry row is the object one block prints, and the entry name is the field the row reads for it. The two
    choice rows state their alternatives as their own fields, so the choice is the whole value for them, which is the
    case the walk can enter. A level the pinned schema declares no attribute for holds no row: `localhost` and
    `panorama` are `block` fields of the `registration` row, the same reading §4.10 rule 3 has for a row that states
    leaf fields only. The row shape declares no location column, so no row states a `location` field, because the
    placement is the fact the placement rule writes.
    """
    table = resource_mapping.LOG_FORWARDING_TABLE
    # `root` names the element the entry row is; the row key carries the group the export holds that element in, which
    # is the fact `LOG_FORWARDING_PATHS` states.
    assert table.root == ENTRY_PATH.rsplit("/", 1)[-1], (table.root, ENTRY_PATH)
    assert sorted(table.rows) == sorted(resource_mapping.LOG_FORWARDING_SHAPE), sorted(table.rows)

    row = _row(ENTRY_PATH)
    # The entry is the object one block prints, and the entry name is the field the row reads for it.
    assert row["shape"] == "object", ENTRY_PATH
    assert row["fields"].get("name") == "string", ENTRY_PATH
    assert entry_coverage.name_field(resource_mapping.LOG_FORWARDING_TYPES[ENTRY_PATH]) == "name"

    for path, row in sorted(resource_mapping.LOG_FORWARDING_SHAPE.items()):
        assert path == ENTRY_PATH or path.startswith(f"{ENTRY_PATH}/"), (path, ENTRY_PATH)
        assert table.field_name(path) == path.rsplit("/", 1)[-1], path
        assert "location" not in row["fields"], path
        for shape_word in row["fields"].values():
            assert shape_word in resource_mapping.SHAPE_WORDS, (path, shape_word)
        # An element inside a `[` container is an entry, so its row states the name rule 4 reads.
        if row["shape"] == "string_list":
            assert row["fields"].get("name") == "string", path
        # A choice row states its alternatives as its own fields, and for these two rows that is the whole value.
        if row["selects"]:
            alternatives = set(row["selects"].values())
            assert alternatives <= set(row["fields"]), (path, row["fields"], row["selects"])
            assert (alternatives == set(row["fields"])) == (row["shape"] == "one_of"), (path, row["shape"])
        if row["shape"] == "one_of":
            assert row["selects"], (path, row["selects"])

    registration = f"{ACTION_PATH}/type/tagging/registration"
    for key in ("localhost", "panorama"):
        assert _row(registration)["fields"][key] == "block", (registration, key)
        assert table.row(f"{registration}/{key}") is None, key
    # Every row that states the entry name states it at the front, which is why the print order cannot be told from
    # the name-first sort on content: that rule is held by the print-site pin, not by a run.
    named = [row for row in resource_mapping.LOG_FORWARDING_SHAPE.values() if "name" in row["fields"]]
    assert named, "the entry row and the entry-list rows state the name rule 4 reads"
    assert all(list(row["fields"]).index("name") == 0 for row in named)


def test_the_choice_rows_are_the_levels_the_provider_reads_as_exactly_one(provider_schema):
    """The log forwarding rows that state `selects` are the choice rows the measurement names, and no others.

    Measured 2026-12-04 with `terraform validate` (provider 2.0.15, Terraform 1.16.2): the two rows each refuse more
    than one of their alternatives and also refuse none, so the provider reads the level as exactly one. `selects` is
    the one place any table states a choice, so a rule that read "a choice stated as fields" would need to say which
    fields form it, which is a second place that states it. No level under this container answered only the path
    fault, so no row states `selects` as an absence: the zone protection rows are the precedent for a level the
    measurement cannot read (§4.12 rule 1). Each mapping is the identity, because each alternative name is one word
    that spells the same both ways. The shape words are the ones the readers already had, so the shape rules are
    unchanged.
    """
    measured = sorted(CHOICE_ROWS)
    assert sorted(p for p, row in resource_mapping.LOG_FORWARDING_SHAPE.items() if row["selects"]) == measured
    for path, keys in sorted(CHOICE_ROWS.items()):
        row = _row(path)
        assert row["selects"] == {key: key for key in keys}, (path, row["selects"])
        assert sorted(row["selects"]) == sorted(keys), (path, row["selects"])
        attributes = _schema_node(provider_schema, path)["nested_type"].get("attributes", {})
        for key in row["selects"]:
            value = row["selects"][key]
            assert value in row["fields"] and attributes[value].get("optional"), (path, key, value)
        # The choice is the whole value for both rows, so both keep the word a choice level has.
        assert set(row["selects"].values()) == set(row["fields"]), (path, row["fields"])
        assert row["shape"] == "one_of", (path, row["shape"])
    assert resource_mapping.SHAPE_TO_SCHEMA.get("one_of") == "single", resource_mapping.SHAPE_TO_SCHEMA
    assert sanity_checks.SHAPE_READS_AS.get("one_of") == "object", sanity_checks.SHAPE_READS_AS
    assert "one_of" in sanity_checks.SHAPE_LEVELS, sanity_checks.SHAPE_LEVELS


def test_the_field_names_reach_the_element_names_through_the_one_rule(converter_module, xml_input_module):
    """The table holds no exception map, so the `-` rule is the whole spelling rule for its field names.

    `PanoramaParser._protocol_xml_name` and `ShapeTable.xml_name` are the one rule that turns a table name into the
    element the input spells, with the exception maps as the only difference (`docs/ARCHITECTURE.md` §4.9 rule 3). The
    log forwarding table states no map, the way the profile table does, so every field name reaches the element name
    through the `-` rule alone, including the `actions` field, whose element is `actions` and not a singular form. The
    fixture states each field of the entry row and the match-list row through the spelling that rule produces, so the
    read and the print reach every field name through one rule.
    """
    table = resource_mapping.LOG_FORWARDING_TABLE
    assert table.exceptions == {}, table.exceptions
    for path, row in sorted(resource_mapping.LOG_FORWARDING_SHAPE.items()):
        for field in row["fields"]:
            assert table.xml_name(field, path) == field.replace("_", "-"), (path, field)

    source = xml_input_module.parse_xml(FIXTURES_DIR / FIXTURE)
    entry = _fixture_entries(source)[ENTRY_PATH][0]
    stated = _stated(ENTRY_PATH, entry)
    assert stated == ["description", "disable_override", "enhanced_application_logging", "match_list"], stated
    match_entry = _fixture_entries(source)[MATCH_PATH][0]
    read = _stated(MATCH_PATH, match_entry)
    assert "action_desc" in read and "log_type" in read and "send_to_panorama" in read, read
    # Each name the rule reaches is the element the fixture holds, so the read used the rule and not a spelling map.
    for field in read:
        element = match_entry.find(table.xml_name(field, MATCH_PATH))
        assert element is not None and element.tag == field.replace("_", "-"), (field, element)


# --- 2. the tables that name the container ------------------------------------


def test_the_container_row_names_the_provider_type():
    """`CONTAINER_TABLE` holds one emitted row for the container, and the row note names the provider type.

    `LOG_FORWARDING_TYPES` is the same fact the row note states, so it is a lookup the print reads and not a second
    decision: the pin compares the two. The container entry is a section entry, so the scan measures it against its
    own row, and the row reads `emitted` with the print, because the table states the body.
    """
    rows = [row for row in container_coverage.CONTAINER_TABLE if row.method == "parse_log_settings"]
    assert [row.path for row in rows] == [ENTRY_PATH], [row.path for row in rows]
    for row in rows:
        assert row.destination == "emitted", row
        assert row.read_via == "pattern", row
        assert row.level == "section", row
        resource = resource_mapping.LOG_FORWARDING_TYPES[row.path]
        assert re.findall(r"panos_[a-z0-9_]+", row.note) == [resource], row
        # The row path is the entry row of the shape table, read through the lookup the other way.
        assert entry_coverage.covering_row(row.path) is row, row.path
        assert resource in resource_mapping.EMITTED_TYPES, row
        assert resource not in resource_mapping.NOT_EMITTED_TYPES, row


def test_the_matrix_row_is_the_entry_row():
    """The matrix row reads the same container as the table, and its properties are the entry row's fields.

    The print writes the fields the entry row declares, so the properties the scan measures are that row's fields
    without the entry name (F4.4 scan shape). The file the row names is the one file the print writes for the run,
    because `write_path.py` states no file shape of its own (`docs/CODEBASE_ASSEMBLY.md` §14). The placement is the
    shape the pinned data source declares for the type, and the entry the row names is the fixture entry the read
    reaches. The type gained its `LOCATION_SCHEMA` row with the print, because the pin that reads every emitted type
    against that table is
    `tests/test_multi_vsys_location.py::test_schema_table_covers_every_emitted_type`.
    """
    resource = resource_mapping.LOG_FORWARDING_TYPES[ENTRY_PATH]
    row = entry_coverage.matrix_row_for(ENTRY_PATH)
    assert row is not None, ENTRY_PATH
    assert row["resource"] == resource, row
    assert row["xml_element"] == f"{ENTRY_PATH}/entry", row
    assert row["fixture"] == FIXTURE, row
    assert row["output_file"] == OUTPUT_FILE, row
    assert row["emitter"] == ("generate_log_forwarding_profiles",), row
    assert row["xml_name"] == ENTRY and row["emitted_name"] == ENTRY, row
    assert sorted(row["properties"]) == sorted(field for field in _row(ENTRY_PATH)["fields"] if field != "name"), (
        row["properties"],
    )
    # The data source mirrors the type, so the placement fact is the pair the data source row states, and the table
    # states no data row of its own.
    placement = resource_mapping.LOCATION_SCHEMA[resource]
    assert "shared" in placement and "device_group" in placement, placement
    assert placement["shared"] == (), placement
    assert resource_mapping.DATA_SOURCE_SCHEMA[resource] == (True, placement), resource_mapping.DATA_SOURCE_SCHEMA


def test_the_table_object_is_the_route_the_owners_read():
    """The four facts the table object states are the facts the owners take, and the object holds no row of its own.

    `name` is the name a finding uses for the table, `word` is the word a finding uses for its levels, `rule` is the
    gate rule that reads these rows, and `root` names the container element the entry row is, so a walk that reads
    the table names no container of its own. `rule` names the function the gate reads these rows through, so the pin
    holds the name and the position together. The parse, the print and the rule take the table as an argument, so the
    readers state no table name of their own, and the object's rows are the table's rows.
    """
    table = resource_mapping.LOG_FORWARDING_TABLE
    assert table.name == "LOG_FORWARDING_SHAPE", table.name
    assert table.word == "log forwarding", table.word
    assert table.rule == "log_forwarding_blocks", table.rule
    assert table.root == ENTRY_PATH.rsplit("/", 1)[-1], (table.root, ENTRY_PATH)
    assert table.rule in sanity_checks.CHECK_ORDER, sanity_checks.CHECK_ORDER
    assert hasattr(sanity_checks, f"check_{table.rule}"), table.rule
    for path in sorted(table.rows):
        assert table.row(path) is resource_mapping.LOG_FORWARDING_SHAPE[path], path
    # The path the readers take is the lookup's key, so no reader states a path of its own.
    assert list(resource_mapping.LOG_FORWARDING_TYPES) == [ENTRY_PATH], resource_mapping.LOG_FORWARDING_TYPES
    assert list(resource_mapping.LOG_FORWARDING_PATHS) == [ENTRY_PATH], resource_mapping.LOG_FORWARDING_PATHS


# --- 3. the parse read --------------------------------------------------------


def test_the_parse_method_states_no_path_of_its_own(converter_module):
    """The parse method reads the one container path through the table, so it states no path of its own
    (F7.1 rule, `docs/ARCHITECTURE.md` §4.9).

    `LOG_FORWARDING_PATHS` is the one statement of the path, so a path written as a string constant inside the method
    would be a second shape owner. The two words the method states are the ones the walk must name: `name`, the
    attribute the mark is read from, and `report`, the destination an entry the choice rule cannot state takes.
    `name` is a field of every row that holds entries, so it is the one field name the method states, and it is
    stated as the name attribute, not as a field the method reads through the table.
    """
    method = converter_module.PanoramaParser.parse_log_settings
    text = inspect.getsource(method)
    constants = _constants(textwrap.dedent(text))
    assert "resource_mapping.LOG_FORWARDING_PATHS" in text, "the method reads the path through the table"
    stated = {value for value in constants if value.startswith("log-settings/")}
    assert stated == set(), (stated, "the method states no path of its own")
    words = {value for value in constants if "/" not in value and " " not in value and "\n" not in value}
    assert words == {"name", "report"}, constants
    # The walk names the two shapes it reads, and the path the walk reads is the table's.
    assert {".//", "./entry"} <= constants, constants
    fields = {field for row in resource_mapping.LOG_FORWARDING_SHAPE.values() for field in row["fields"]}
    assert constants & fields == {"name"}, constants & fields


def test_the_parse_reads_the_path_the_table_states(converter_module, xml_input_module):
    """The container key the parse answers is `LOG_FORWARDING_PATHS`, in the order the table states it (F7.1 rule).

    The return order is what `tests/test_multi_vsys_location.py` reads, so the order the method answers is the order
    the one statement of the path states, not an order the method wrote of its own. The list the method returns is the
    list the print reads, so an entry the choice rule refused is not in it, which the print pin reads from the same
    marks.
    """
    source = xml_input_module.parse_xml(FIXTURES_DIR / FIXTURE)
    parser = converter_module.PanoramaParser(source)
    containers = parser.parse_log_settings()
    assert list(containers) == list(resource_mapping.LOG_FORWARDING_PATHS), list(containers)
    entries = containers[ENTRY_PATH]
    fixture = _fixture_entries(source)[ENTRY_PATH]
    refused = sorted(
        node.get("name") for node in fixture if parser.ledger.mark_for(node) and parser.ledger.mark_for(node)["detail"]
    )
    kept = sorted(entry["name"] for entry in entries)
    assert kept == sorted(node.get("name") for node in fixture if node.get("name") not in refused), (kept, refused)
    # The fixture states one alternative per choice level, so the read refused no entry.
    assert refused == [] and len(entries) == 1, (refused, len(entries))


def test_the_parse_marks_every_entry_it_reads(converter_module, xml_input_module):
    """One mark per entry, each carrying the five scope facts and its row's fields (F4.3 rule 1).

    The entry sits in the shared section, so the mark holds the scope facts the print reads to choose the sub-block,
    and the recorded object holds every field the row states, empty where the input states none.
    `captured_fields` is the scan's view of that object: the fields that hold a value, because a field the parse
    stored empty is not a property an output read (F4.3 rule 3). An entry inside an entry list is a property level, so
    the scan measures it against the row that covers its section, which is the entry row, and no row covers the level
    inside the entry.
    """
    source = xml_input_module.parse_xml(FIXTURES_DIR / FIXTURE)
    parser = converter_module.PanoramaParser(source)
    parser.parse_log_settings()
    table = resource_mapping.LOG_FORWARDING_TABLE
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
            if path == ENTRY_PATH:
                assert entry_coverage.matrix_row_for(path) is not None, name
                assert entry_coverage.covering_row(path).destination == "emitted", name
            else:
                # An entry inside an entry is a property level, so no row covers it and the scan counts it on the
                # entry that holds it.
                assert entry_coverage.matrix_row_for(path) is None, (path, name)


# --- 4. the print -------------------------------------------------------------


def test_the_print_site_states_no_sort_rule(converter_module):
    """The order rule is `hcl_value`'s, so the log forwarding print site states no sort of its own.

    Every log forwarding row puts the entry name first, so content cannot tell the row order from the name-first sort:
    the print site is the only place this can be read. The fields come from the table through the one walk, so the
    print site states no order and no field name of its own, as the filter, certificate and profile print sites do in
    `tests/test_filter_containers.py::test_the_print_sites_state_no_second_order_rule`. The file the site writes is the
    one the matrix row names, so the site states no file shape beyond that name.
    """
    text = inspect.getsource(converter_module.TerraformGenerator.generate_log_forwarding_profiles)
    assert "sorted(" not in text, "the print site states no sort rule"
    assert "_protocol_fields(" in text, "the print reads the row through the table"
    fields = {field for row in resource_mapping.LOG_FORWARDING_SHAPE.values() for field in row["fields"]}
    stated = _constants(textwrap.dedent(text))
    assert stated & fields == {"name"}, (stated & fields, "the only field name the print states is the entry name")
    assert "resource_mapping.LOG_FORWARDING_PATHS" in text and "resource_mapping.LOG_FORWARDING_TYPES" in text, text
    assert f'"{entry_coverage.matrix_row_for(ENTRY_PATH)["output_file"]}"' in text, text


def test_the_print_rule_hands_one_field_to_the_shape_rule(converter_module):
    """The level rule reads the row through the table and hands each field to the rule that prints one field.

    `_protocol_print` is the one place that decides how a field prints as the shape word its row states, so the level
    rule keeps only the answer a `block` row has and the drop rule for a value the export stated nothing for. The
    print rule hands back the level rule for an alternative a choice row does not state as a field, because such an
    alternative is a level the export states by presence, so the fields it stored empty drop: a choice whose
    alternative is a level prints the fields the entry states for it and nothing else.
    """
    level = inspect.getsource(converter_module.TerraformGenerator._protocol_fields)
    helper = inspect.getsource(converter_module.TerraformGenerator._protocol_print)
    assert "_protocol_print(" in level, "the level rule hands each field to the print rule"
    assert 'row["shape"] == "block"' in level, "the level rule keeps the answer a block row has"
    assert "_protocol_fields(" in helper, "the print rule hands back the level rule for an alternative it cannot read"
    for word in resource_mapping.SHAPE_WORDS:
        if word == "block":
            continue
        assert f'"{word}"' not in level, (word, "the shape word is read in the print rule, not at the level")
    for word in ("member_list", "string_list", "one_of", "object"):
        assert f'"{word}"' in helper, (word, "the print rule is where the shape word prints")


def test_the_print_prints_the_fields_the_entry_row_declares(converter_module, xml_input_module, tmp_path):
    """One block per entry, in the entry row's field order, in the one file the run writes.

    A level the row states as `object` prints as one object, a `string_list` level prints one object per element, a
    `member_list` field prints as the values the element holds, and the block prints the fields the input states in the
    order the row states them, because the row order is the one order rule (`hcl_value`, `docs/ARCHITECTURE.md` §4.9).
    `name` is a field of the row, so it prints where the row states it. The block prints the fields the parse kept for
    the entry, so a field the input does not state prints nothing, and the file the run wrote is the one the matrix row
    names. The per-entry report names the entry through the matrix row, because the row covers the container the entry
    is.
    """
    files = _run(FIXTURE, tmp_path)
    tf = tf_files(tmp_path)
    blocks = _printed_blocks(tf)
    table = resource_mapping.LOG_FORWARDING_TABLE
    source = xml_input_module.parse_xml(FIXTURES_DIR / FIXTURE)
    parser = converter_module.PanoramaParser(source)
    parser.parse_log_settings()
    entry = _fixture_entries(source)[ENTRY_PATH][0]
    mark = parser.ledger.mark_for(entry)
    assert mark["detail"] == "", mark
    block = blocks[entry.get("name")]
    # `location` is the placement sub-block, which the shape rule leaves to `location_present`.
    printed = _block_fields(block)
    assert set(printed) == {"name"} | set(parser.ledger.captured_fields(mark)), sorted(printed)
    row_fields = list(table.row(ENTRY_PATH)["fields"])
    assert list(printed) == [field for field in row_fields if field in printed], list(printed)
    for field, shape_word in table.row(ENTRY_PATH)["fields"].items():
        if field in printed:
            reads_as = sanity_checks.SHAPE_READS_AS.get(shape_word, shape_word)
            assert sanity_checks.value_shape(printed[field]) == reads_as, (field, shape_word)

    # The `string_list` level prints one object per element in the order the fixture holds them, and each object holds
    # the fields that element states in its row's order.
    match_entry = import_blocks.fields_at(
        import_blocks.container_body(import_blocks.elements_of(printed["match_list"])[0])
    )
    assert list(match_entry) == [field for field in table.row(MATCH_PATH)["fields"] if field in match_entry], list(
        match_entry
    )
    # A `member_list` field prints as the values, not as entries, so a member is the value itself.
    assert import_blocks.elements_of(match_entry["send_email"]) == ('"siem@example.com"',), match_entry["send_email"]

    # The run wrote the one file the matrix row names for the shape, plus the two files every run writes.
    written_files = sorted({Path(key).name for key in tf_files(tmp_path)})
    assert written_files == sorted({OUTPUT_FILE, "provider.tf", "variables.tf"}), written_files

    report = files["CONVERSION_REPORT.txt"]
    lines = _report_lines(report)
    assert len(lines) == 1, lines
    assert resource_mapping.LOG_FORWARDING_TYPES[ENTRY_PATH] in lines[0], lines
    captured = lines[0].split("captured: ")[1].split("  property entries:")[0].split(", ")
    assert captured == sorted(parser.ledger.captured_fields(mark)), lines[0]
    assert int(lines[0].split("property entries:")[1]) == parser.ledger.property_entry_count(entry), lines[0]


def test_the_choice_levels_print_the_one_key_selects_names(tmp_path):
    """The print path: each choice level the run reaches prints the one key `selects` names.

    The parse reads the fields the entry states, so the run can only print the one alternative the input states. The
    fixture states both choice rows, each read through the child branch, because the export states the choice as an
    element under the level. An alternative the row states as a level prints as the fields that element holds, so the
    fields the entry states nothing for drop, which is the case the print rule for one field holds.
    """
    _run(FIXTURE, tmp_path)
    tf = tf_files(tmp_path)
    blocks = _printed_blocks(tf)
    table = resource_mapping.LOG_FORWARDING_TABLE
    source = xml_input.parse_xml(FIXTURES_DIR / FIXTURE)
    entry = _fixture_entries(source)[ENTRY_PATH][0]
    for path in sorted(CHOICE_ROWS):
        level = _entry_level(entry, path)
        assert level is not None, path
        row = table.row(path)
        child = next((c for c in level if c.tag in row["selects"]), None)
        assert child is not None, (path, [c.tag for c in level])
        value = child.tag
        assert value in CHOICE_ROWS[path], (path, value)
        key = row["selects"][value]
        assert key == table.field_name(f"{path}/{key}"), (path, key)
        printed = _printed_level(blocks[entry.get("name")], path)
        chosen = sorted(field for field in printed if field in set(row["selects"].values()))
        assert chosen == [key], (path, sorted(printed))
        # The alternative is a level the walk enters, so it prints only the fields the element states.
        assert sanity_checks.value_shape(printed[key]) == "object", (path, printed[key])
        inner = import_blocks.fields_at(import_blocks.container_body(printed[key]))
        sub = f"{path}/{key}"
        sub_row = table.row(sub)
        stated = sorted(name for name in sub_row["fields"] if child.find(table.xml_name(name, sub)) is not None)
        assert sorted(inner) == stated, (path, key, sorted(inner), stated)
        # The number field the entry states nothing for prints nothing, and a level alternative prints the one key its
        # own row selects, so the printed value is not the text the element holds.
        for name in stated:
            word = sub_row["fields"][name]
            if word in ("number", "object", "one_of", "block"):
                continue
            if word == "member_list":
                assert inner[name] == f'[ "{child.find(table.xml_name(name, sub)).text.strip()}" ]', (path, key, name)
            else:
                assert inner[name] == f'"{child.find(table.xml_name(name, sub)).text.strip()}"', (path, key, name)
        assert "timeout" not in inner and "tags" not in inner, inner
        # The `registration` alternative is itself a choice row, so the child branch reads it as the one key.
        if sub_row["shape"] == "one_of":
            chosen = sorted(field for field in inner if field in set(sub_row["selects"].values()))
            assert len(chosen) == 1, (path, key, chosen)


def test_an_entry_inside_an_entry_list_the_table_cannot_state_prints_no_entry(converter_module, tmp_path):
    """The choice rule's reason, read through the record: an entry inside an entry list that states no key the row
    selects is marked for the report and prints no entry, so the parent list holds no element for it.

    The fixture states one alternative per choice level, so this pin builds its own input: one profile entry whose
    `actions` entry states a `type` element the row does not select. The entry is marked for the report with the
    reason the mapping cannot name a value for it, and the print reads the list the parse returns, so it writes no
    element for the refused entry: the parent match-list entry prints no `actions` field at all. The level that holds
    the refused entry is a property level inside a config-object entry, so no matrix row covers it, and the report
    counts it on the parent row instead of printing a line for it.
    """
    content = tmp_path / "no_choice.xml"
    content.write_text(
        '<?xml version="1.0"?>\n<config version="10.0.0">\n  <shared>\n    <log-settings>\n      <profiles>\n'
        '        <entry name="No-Choice">\n          <description>States no key the choice selects</description>\n'
        "          <match-list>\n"
        '            <entry name="Match-Any">\n              <actions>\n'
        '                <entry name="Log-Tag">\n                  <type>\n                    <bit>x</bit>\n'
        "                  </type>\n                </entry>\n"
        "              </actions>\n            </entry>\n"
        "          </match-list>\n        </entry>\n      </profiles>\n    </log-settings>\n  </shared>\n</config>\n",
        encoding="utf-8",
    )
    out = tmp_path / "out"
    files = _run(str(content), out)
    source = xml_input.parse_xml(content)
    parser = converter_module.PanoramaParser(source)
    parsed = parser.parse_log_settings()
    parent = source.root.findall(f".//{_element_path(ENTRY_PATH)}/entry")[0]
    action_entry = _entry_level(parent, ACTION_PATH)
    mark = parser.ledger.mark_for(action_entry)
    assert mark is not None, action_entry.get("name")
    stated = action_entry.find(resource_mapping.LOG_FORWARDING_TABLE.xml_name("type", ACTION_PATH))
    value = next(iter(stated)).tag
    assert mark["detail"] == f"type {value} is not a value {resource_mapping.LOG_FORWARDING_TABLE.name} states", mark
    assert parser.ledger.destination(action_entry) == "report", mark
    assert not parser.ledger.is_report_entry(action_entry), "an entry inside an entry has no line of its own"

    # The print reads the list this method returns, so the refused entry is not in it and the run wrote no element.
    assert action_entry.get("name") not in {record["name"] for record in parsed[ENTRY_PATH]}, parsed
    blocks = _printed_blocks(tf_files(out))
    assert list(blocks) == [parent.get("name")], sorted(blocks)
    printed = _block_fields(blocks[parent.get("name")])
    assert "match_list" in printed and "actions" not in printed, sorted(printed)
    assert len(import_blocks.elements_of(printed["match_list"])) == 1, printed["match_list"]
    inner = import_blocks.fields_at(import_blocks.container_body(import_blocks.elements_of(printed["match_list"])[0]))
    assert inner == {"name": '"Match-Any"'}, inner

    # The report names the entry the matrix row covers and counts the refused entry on it.
    lines = _report_lines(files["CONVERSION_REPORT.txt"])
    assert len(lines) == 1, lines
    assert action_entry.get("name") not in lines[0], lines
    assert parent.get("name") in lines[0], lines
    assert (
        int(lines[0].split("property entries:")[1])
        == parser.ledger.property_entry_count(parent)
        == len(parent.findall(".//entry"))
    ), (parent, lines[0])
    assert entry_coverage.matrix_row_for(MATCH_PATH) is None, MATCH_PATH
    assert entry_coverage.covering_row(ENTRY_PATH).destination == "emitted", ENTRY_PATH


# --- 5. the golden case -------------------------------------------------------


def test_the_golden_case_holds_a_real_run_for_the_container():
    """The corpus case for this container is a real run, so a table change moves the golden with it.

    The kitchen-sink case carries one log forwarding entry that states the entry row's two fields and no key the
    choice selects, so the property scan scope, the per-entry report and the `.tf` golden move together for the same
    table. That entry states no choice, so a table change that moved a choice row moved no golden line: the choice
    print is held by the run pin above, not by the golden.
    """
    golden = sorted((GOLDEN_DIR / "kitchen_sink").rglob(OUTPUT_FILE))
    assert golden, "no golden .tf for the log forwarding case"
    text = "\n".join(path.read_text(encoding="utf-8") for path in golden)
    assert f'resource "{resource_mapping.LOG_FORWARDING_TYPES[ENTRY_PATH]}"' in text, text
    assert ENTRY in text, text
    block = sanity_checks.blocks({Path(golden[0]).name: text}, ("resource",))[0]
    assert _block_fields(block) == {"name": f'"{ENTRY}"', "description": '"Forward logs to SIEM"'}, block.body
    row = entry_coverage.matrix_row_for(ENTRY_PATH)
    assert Path(golden[0]).name == row["output_file"], (golden[0], row["output_file"])


# --- 6. the gate rule, the findings it can report, and its position -----------

# One entry written as the table states it, so the change a pin makes is the only finding the rule can read. Each
# entry inside a `[` container states the name the row reads for it, and each choice row states one key.
GOOD_ENTRY = '  name = "Log-To-SIEM"\n  match_list = [\n    {\n      name = "Match-Any"\n    }\n  ]\n'
GOOD_MATCH = (
    '  name = "Log-To-SIEM"\n  match_list = [\n    {\n      name = "Match-Any"\n'
    '      send_email = [ "ops@example.com" ]\n    }\n  ]\n'
)
GOOD_REG = (
    '  name = "Log-To-SIEM"\n  match_list = [\n    {\n      name = "Match-Any"\n      actions = [\n'
    '        {\n          name = "Log-Tag"\n          type = {\n            tagging = {\n'
    '              action = "log"\n              registration = {\n                remote = {\n'
    '                  http_profile = "siem-profile"\n                }\n              }\n            }\n          }\n'
    "        }\n      ]\n    }\n  ]\n"
)

# The block body the rule reads at each choice row, written as the table states the levels above it, with `@keys@`
# the keys the pin writes at the choice row. The choice is the whole value of the level, so the keys are what the
# rule reads there.
CHOICE_BODY = {
    TYPE_PATH: (
        '  name = "Log-To-SIEM"\n  match_list = [\n    {\n      name = "Match-Any"\n      actions = [\n'
        '        {\n          name = "Log-Tag"\n          type = {\n@keys@\n          }\n        }\n      ]\n'
        "    }\n  ]\n"
    ),
    REGISTRATION_PATH: (
        '  name = "Log-To-SIEM"\n  match_list = [\n    {\n      name = "Match-Any"\n      actions = [\n'
        '        {\n          name = "Log-Tag"\n          type = {\n            tagging = {\n'
        '              action = "log"\n              registration = {\n@keys@\n              }\n            }\n'
        "          }\n        }\n      ]\n    }\n  ]\n"
    ),
}
KEY_INDENT = {TYPE_PATH: 12, REGISTRATION_PATH: 16}


def _choice_body(path: str, keys) -> str:
    """The block body that reaches the choice row `path` and states `keys` there."""
    keys_text = "".join(" " * KEY_INDENT[path] + f"{key} = {{}}\n" for key in keys)
    return CHOICE_BODY[path].replace("@keys@", keys_text)


def test_the_rule_reads_the_block_through_the_gate_readers():
    """The rule takes the file text, so a hand-written block is an input the gate reads, and the block it reads is
    the same object the reader gives every other block rule. The rule calls the shared shape rules, so it states no
    reader and no helper of its own.
    """
    block = (
        f'resource "{resource_mapping.LOG_FORWARDING_TYPES[ENTRY_PATH]}" "{LOCAL}" {{\n'
        "  location = { shared = {} }\n"
        f'  name = "{ENTRY}"\n}}\n'
    )
    read = sanity_checks.blocks({OUTPUT_FILE: block}, ("resource",))
    assert [b.address for b in read] == [f"{resource_mapping.LOG_FORWARDING_TYPES[ENTRY_PATH]}.{LOCAL}"], read
    assert _block_fields(read[0])["name"] == f'"{ENTRY}"', block
    body = _rule_source().split("\n", 1)[1]
    assert "blocks(files, " in body and "import_blocks.fields_at(" in body, body
    assert "_shape_choice_findings(" in body and "_shape_field_findings(" in body, body
    assert "def " not in body and "re.search" not in body and "re.compile" not in body, (
        "the rule states no reader and no helper of its own"
    )


def test_the_type_row_lookup_is_the_table_read_the_other_way():
    """The rule reads `LOG_FORWARDING_TYPES` through `log_forwarding_path`, so it states no resource type."""
    for path, resource in sorted(resource_mapping.LOG_FORWARDING_TYPES.items()):
        assert resource_mapping.log_forwarding_path(resource) == path, (path, resource)
    assert resource_mapping.log_forwarding_path("panos_zone") is None
    rule = _rule_source()
    assert not any(name in rule for name in resource_mapping.LOG_FORWARDING_TYPES.values()), (
        "the rule states no type of its own"
    )


def test_the_gate_does_not_read_the_location_sub_block():
    """The placement is the `location_present` rule, so the shape rule reads the block's own fields only."""
    block = (
        f'resource "{resource_mapping.LOG_FORWARDING_TYPES[ENTRY_PATH]}" "{LOCAL}" {{\n'
        '  location = {\n    template = {\n      name = "FW-Template"\n    }\n  }\n'
        f'  name = "{ENTRY}"\n}}\n'
    )
    read = sanity_checks.blocks({OUTPUT_FILE: block}, ("resource",))
    assert "location" in import_blocks.fields_at(read[0].body), block
    assert "location" not in _row(ENTRY_PATH)["fields"], _row(ENTRY_PATH)["fields"]
    assert sanity_checks.check_log_forwarding_blocks({OUTPUT_FILE: block}) == [], block


def test_the_entry_name_is_the_field_the_entry_row_declares():
    """The entry name is a field the entry row declares, so the rule reads it through the element rule and not
    through the naming rule: the two agree on `name` for this type, the way they do for the seven profile types, and
    the rule states no field name the table declares. The only name the rule states is `location`, the sub-block
    `location_present` owns. A block that states no name reports nothing, because the field rule reads only the
    fields the block states.
    """
    resource = resource_mapping.LOG_FORWARDING_TYPES[ENTRY_PATH]
    assert entry_coverage.name_field(resource) == "name", resource
    assert _row(ENTRY_PATH)["fields"].get("name") == "string", ENTRY_PATH
    rule = _rule_source()
    fields = {field for row in resource_mapping.LOG_FORWARDING_TABLE.rows.values() for field in row["fields"]}
    stated = _constants(rule)
    assert stated & fields == set(), stated & fields
    assert "location" in stated, "the rule names the sub-block it excludes"
    assert _findings('  description = "Forward logs to SIEM"\n') == []


def test_the_table_states_a_row_for_every_level_the_walk_enters():
    """The level half of the first finding cannot fire for a log forwarding block, and the sensitive half cannot
    fire, so the pin holds both as absences at the table.

    Every field the walk enters has a row under it, so the level finding has no level to name. The two `block`
    fields of the `registration` row read as object values and are not levels, so the walk stops at them, which is
    the reading §4.13 rule 2 states. `sensitive` is empty for every row, the fact the schema pin reads, so the
    sensitive rule has no field to read.
    """
    table = resource_mapping.LOG_FORWARDING_TABLE
    for path, row in sorted(table.rows.items()):
        for field, shape in row["fields"].items():
            if shape in sanity_checks.SHAPE_LEVELS:
                assert table.row(f"{path}/{field}") is not None, (path, field)
            else:
                assert table.row(f"{path}/{field}") is None, (path, field)
        assert row["sensitive"] == frozenset(), (path, row["sensitive"])
    registration = f"{ACTION_PATH}/type/tagging/registration"
    for key in ("localhost", "panorama"):
        assert _row(registration)["fields"][key] == "block", (registration, key)
        assert key not in sanity_checks.SHAPE_LEVELS, key


def test_the_gate_refuses_a_field_the_row_does_not_declare():
    """Finding 1, first half: a field the row does not declare, at the block's own level and inside an entry."""
    assert _findings(GOOD_ENTRY) == [], GOOD_ENTRY
    findings = _findings(GOOD_ENTRY + '  made_up = "x"\n')
    assert [f.detail for f in findings] == [
        _detail(ENTRY_PATH, "made_up is not a field LOG_FORWARDING_SHAPE declares")
    ], findings
    assert [f.check for f in findings] == ["log_forwarding_blocks"], findings
    assert findings[0].severity == sanity_checks.FAIL, findings[0]
    findings = _findings(
        GOOD_MATCH.replace('      name = "Match-Any"\n', '      name = "Match-Any"\n      made_up = "x"\n')
    )
    assert [f.detail for f in findings] == [
        _detail(MATCH_PATH, "made_up is not a field LOG_FORWARDING_SHAPE declares")
    ], findings


def test_the_gate_refuses_a_value_read_as_another_shape():
    """Finding 1, second half: a value the reader reads differently from the shape the row states."""
    assert _findings(GOOD_ENTRY) == [], GOOD_ENTRY
    findings = _findings(GOOD_ENTRY.replace("match_list = [", 'match_list = "Match-Any"'))
    assert [f.detail for f in findings] == [_detail(ENTRY_PATH, "match_list is not a string_list value")], findings
    assert _findings(GOOD_MATCH) == [], GOOD_MATCH
    # A `member_list` field reads as a `[` value whose members are values, so its shape word is the family word.
    findings = _findings(GOOD_MATCH.replace('send_email = [ "ops@example.com" ]', 'send_email = "ops@example.com"'))
    assert [f.detail for f in findings] == [_detail(MATCH_PATH, "send_email is not a member_list value")], findings
    assert _findings(GOOD_REG) == [], GOOD_REG
    findings = _findings(GOOD_REG.replace('http_profile = "siem-profile"', "http_profile = {}"))
    assert [f.detail for f in findings] == [
        _detail(f"{REGISTRATION_PATH}/remote", "http_profile is not a string value")
    ], findings


def test_the_gate_reads_the_choice_at_the_level_the_walk_enters():
    """Finding 2: each row that states `selects` is read for the one key it selects, at the level the row states.

    For this table the choice is the whole value of the level, and both choice rows are levels under the entry row,
    which states no choice, so the choice finding can only come from a level the walk enters. One helper
    (`_shape_choice_findings`) serves all five tables, so the wording is the wording the choice rule states, read
    through the table object. Both directions are read: more than one alternative, and none. One alternative is not
    a finding, and a key the row states no `selects` entry for is the other wording the same helper states.
    """
    for path in sorted(CHOICE_ROWS):
        alternatives = sorted(_row(path)["selects"].values())
        findings = _findings(_choice_body(path, alternatives))
        assert [f.detail for f in findings] == [
            _detail(path, f"states {len(alternatives)} keys, which is not the one key LOG_FORWARDING_SHAPE selects")
        ], (path, findings)
        assert [f.check for f in findings] == ["log_forwarding_blocks"], findings
        findings = _findings(_choice_body(path, ()))
        assert [f.detail for f in findings] == [
            _detail(path, "states 0 keys, which is not the one key LOG_FORWARDING_SHAPE selects")
        ], (path, findings)
        for key in alternatives:
            assert _findings(_choice_body(path, (key,))) == [], (path, key)
    findings = _findings(_choice_body(TYPE_PATH, ("made_up",)))
    assert [f.detail for f in findings] == [
        _detail(TYPE_PATH, "key made_up is not a key LOG_FORWARDING_SHAPE selects")
    ], findings
    # The entry row states no choice, so the field rule still reads the block's own fields.
    assert _findings('  name = "Log-To-SIEM"\n  description = "Forward logs to SIEM"\n') == []
    findings = _findings('  name = "Log-To-SIEM"\n  made_up = {}\n')
    assert [f.detail for f in findings] == [
        _detail(ENTRY_PATH, "made_up is not a field LOG_FORWARDING_SHAPE declares")
    ], findings


def test_the_gate_refuses_an_element_that_states_no_name():
    """Finding 3: an element inside a `[` container is an entry, so it carries the name the row reads for it."""
    assert _findings(GOOD_MATCH) == [], GOOD_MATCH
    findings = _findings(GOOD_MATCH.replace('      name = "Match-Any"\n', ""))
    assert [f.detail for f in findings] == [_detail(MATCH_PATH, "element states no name")], findings
    assert _findings(GOOD_REG) == [], GOOD_REG
    findings = _findings(GOOD_REG.replace('          name = "Log-Tag"\n', ""))
    assert [f.detail for f in findings] == [_detail(ACTION_PATH, "element states no name")], findings


def test_the_gate_reads_the_run_and_reports_nothing(tmp_path):
    """The block the run wrote for the fixture entry reports no finding, and the report states the check.

    The run's summary is the whole gate, so the pin reads the report the run wrote, not a hand-built row. The
    position is `CHECK_ORDER`'s own statement of gate order: `log_forwarding_blocks` is read after
    `profile_blocks`, which keeps the five shape-table rules in one group, and the report names every check in that
    order.
    """
    files = _run(FIXTURE, tmp_path)
    assert sanity_checks.check_log_forwarding_blocks(tf_files(tmp_path)) == [], tf_files(tmp_path)
    report = files["SANITY_REPORT.txt"]
    line = next(line for line in report.split("\n") if line.startswith("log_forwarding_blocks"))
    assert "PASS" in line, report
    assert next(line for line in report.split("\n") if line.startswith("Result:")) == "Result: PASS (0 FAIL, 0 WARN)", (
        report
    )
    assert sanity_checks.CHECK_ORDER.index("log_forwarding_blocks") == (
        sanity_checks.CHECK_ORDER.index("profile_blocks") + 1
    ), sanity_checks.CHECK_ORDER
    named = [line.split()[0] for line in report.split("\n") if line.split(" ")[0] in sanity_checks.CHECK_ORDER]
    assert named == list(sanity_checks.CHECK_ORDER), named
