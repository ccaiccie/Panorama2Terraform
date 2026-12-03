"""The response builder (`tools/build_api_responses.py`): the documented envelope shape as data, the identity rule
as data, and the rule that the builder writes no file (`docs/ARCHITECTURE.md` §1.1,
`docs/API_DOCUMENTATION_AND_MOCKS.md` §3 Option A and §4 requirement 1 and 3).

Six groups:

1. The read rule: the tool reads a fixture when the F3.8 input rule accepts it, so a hostile fixture is skipped by
   rule and not by name, and the tool's decision agrees with `xml_input` for every committed fixture. The tool names
   no fixture in its source, and it reads the corpus and not the committed response set.
2. The tables are data: each table the tool states is a literal with one row shape, and the tool imports no tool
   module, because `tools/` is not on the test path.
3. The identity rule, held against the owner: the entry name the tool computes agrees with `source_fetch.ApiRequest`
   for each accepted request shape, the parts of the rule are read through `source_fetch.py`, and the identity
   carries no credential.
4. The envelope data, held against the response check by measurement: the success bytes the tool assembles are bytes
   the door accepts for the request the tool names, the same content read under the tool's error status value is
   refused, and the error half fills no name, no code value and no detail value.
5. Content survives the envelope: for every accepted fixture the response the tool prints reads through the door and
   the tree the door holds is the fixture's tree.
6. The generator, not a pin, and the run: the tool writes no file, so the response set stays the set the pins read;
   it takes no command-line path, so it reads only the committed corpus; two runs answer the same bytes; the run
   prints one block per accepted fixture, in the read order, and one line per fixture it skipped, and each block
   carries the prolog that names the identity, the entry name, the fixture the content came from, and the doc-derived
   label.

`tools/` is not on the test path, because the developer scripts are not tool modules (§1.1), so this test reads the
tool's tables and functions through `importlib` on the path `tests/conftest.py` builds once, and reads the identity
rule and the response check through `source_fetch.py`, the owner. No test calls a network: every response is read
through an injected producer.
"""

import ast
import contextlib
import importlib.util
import inspect
import io
import xml.etree.ElementTree as ET

import source_fetch
from conftest import FIXTURES_DIR, RESPONSES_DIR, TOOLS_DIR, corpus_fixtures, input_refusal

TOOL_PATH = TOOLS_DIR / "build_api_responses.py"
_spec = importlib.util.spec_from_file_location("build_api_responses", TOOL_PATH)
tool = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tool)

# One request per accepted shape the owner's table states, read through the owner, so this file states no shape rule
# of its own. The declared part is what the tool's table pairs with the shape.
REQUESTS = (
    (source_fetch.EXPORT_TYPE, ""),
    (source_fetch.CONFIG_TYPE, "device-group"),
    (source_fetch.OP_TYPE, "show system info"),
)


def _request(shape: str, declared: str) -> source_fetch.ApiRequest:
    """The owner's request for one shape, built from the part the tool's table pairs with that shape."""
    part = tool.DECLARED_PART.get(shape)
    return source_fetch.ApiRequest(
        host=tool.HOST,
        path=declared if part == source_fetch.PATH_PARAM else "",
        command=declared if part == source_fetch.CMD_PARAM else "",
    )


def _tables() -> dict[str, ast.expr]:
    """The tool's tables, read through `ast` so the pin can refuse a table written as a build."""
    tree = ast.parse(TOOL_PATH.read_text(encoding="utf-8"))
    held = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            held[node.targets[0].id] = node.value
    return held


def _tree(element: ET.Element) -> tuple:
    """An element as content, so the indentation the envelope adds is not part of the comparison."""
    return (
        element.tag,
        (element.text or "").strip(),
        tuple(sorted(element.attrib.items())),
        tuple(_tree(child) for child in element),
    )


def _tool_literals() -> set[str]:
    """Every string the tool states, including its comments on itself.

    The pin that reads the tool's own path statements reads them through `_tables()` instead, because the tool's
    comments about the response set are not path statements.
    """
    return {
        node.value
        for node in ast.walk(ast.parse(TOOL_PATH.read_text(encoding="utf-8")))
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    }


# --- 1. The read rule ----------------------------------------------------------


def test_the_read_rule_is_the_input_rule_read_on_committed_files():
    """For every committed fixture the tool's read decision agrees with the door, so the tool states the same rule
    the tool's entry points use (`docs/ARCHITECTURE.md` §3) and not a name list.

    The door is read through `tests/conftest.py::input_refusal`, the one place the test set decides which fixtures a
    corpus pin reads, so the agreement is with `xml_input`'s rule and not with a copy of it. The tool states the DTD
    check and the parse only, so the size check the door also runs has nothing to refuse on a committed fixture.
    """
    for path in sorted(FIXTURES_DIR.glob("*.xml")):
        assert (tool.refusal_reason(path) is None) == (input_refusal(path) is None), (
            path.name,
            tool.refusal_reason(path),
        )


def test_the_tool_names_no_fixture_in_its_source():
    """The read set cannot be a list of names: no committed fixture's name appears as a literal in the tool, so the
    hostile skip is the rule's decision. The corpus pattern (`*.xml`) is the directory the tool reads."""
    literals = _tool_literals()
    corpus = {path.name for path in sorted(FIXTURES_DIR.glob("*.xml"))}
    assert not (corpus & literals), sorted(corpus & literals)
    assert any("*" in value for value in literals), "the tool names the directory pattern, not a fixture"


def test_the_tool_reads_the_corpus_and_not_the_response_set():
    """A committed response is not corpus material (`docs/ARCHITECTURE.md` §1.1), so the tool reads the corpus and
    never the response set, and the path data it states names no response set."""
    assert tool.FIXDIR == FIXTURES_DIR, "the tool reads the corpus the pins state"
    assert tool.FIXDIR != RESPONSES_DIR, "the response set is not part of the corpus"

    # The tool's data statements, read as data: the strings inside its tables and its path are the words it can read
    # a file from, so the response set cannot appear among them.
    stated = set()
    for value in _tables().values():
        for node in ast.walk(value):
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                stated.add(node.value)
    assert not any("responses" in value for value in stated), sorted(stated)

    read = [path.name for path in sorted(FIXTURES_DIR.glob("*.xml")) if tool.refusal_reason(path) is None]
    assert read == corpus_fixtures(), read
    assert not (set(read) & {path.name for path in RESPONSES_DIR.glob("*.xml")}), read


# --- 2. The tables are data ---------------------------------------------------


def test_the_tool_tables_are_data_with_one_row_shape():
    """Each table the tool states is a literal, so a pin can read it as data, and each row has the one shape the
    table states: the envelope row is the fields the tool names, and the shape rows are pairs of param words.

    The tool imports no tool module, because `tools/` is not on the test path (§1.1), so the tool states the rules it
    holds as data here and the pins below hold each one against its owner.
    """
    tables = _tables()
    for name in ("ENVELOPE_FIELDS", "ENVELOPE_SHAPE", "SHAPE_PARAMS", "DECLARED_PART"):
        assert name in tables, (name, "the tool states the table, not a build of it")
        assert isinstance(tables[name], (ast.Tuple, ast.Dict)), (name, "the table is data")

    fields = ast.literal_eval(tables["ENVELOPE_FIELDS"])
    shape = ast.literal_eval(tables["ENVELOPE_SHAPE"])
    assert sorted(shape) == sorted(fields), (sorted(shape), sorted(fields), "the row is the fields it states")

    params = ast.literal_eval(tables["SHAPE_PARAMS"])
    assert all(
        isinstance(row, tuple) and all(isinstance(pair, tuple) and len(pair) == 2 for pair in row)
        for row in params.values()
    ), params
    assert all(isinstance(name, str) for name in ast.literal_eval(tables["DECLARED_PART"]))

    tree = ast.parse(TOOL_PATH.read_text(encoding="utf-8"))
    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.update(name.name.split(".")[0] for name in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module.split(".")[0])
    assert imports == {"hashlib", "sys", "xml", "pathlib"}, sorted(imports)


# --- 3. The identity rule, held against the owner ------------------------------


def test_the_identity_name_is_the_key_free_identity_hash_the_record_reads():
    """`docs/API_DOCUMENTATION_AND_MOCKS.md` §4 requirement 1: the builder names each response by the identity hash
    the record reads as `cache_entry`, computed through the identity rule and not by assembling a path. Every part of
    the rule is read through `source_fetch.py`, the owner, so this pin states no identity rule of its own.

    Measured on one request per accepted shape the owner's table states, on the name the tool computes for the same
    request, and on the name inside the block the tool prints for a committed fixture. The name is hex, so no word of
    the part a request declares can appear inside it, which is the absence that says the name is not an assembled
    path.
    """
    assert tool.SHAPE_PARAMS == source_fetch.SHAPE_PARAMS, (tool.SHAPE_PARAMS, source_fetch.SHAPE_PARAMS)
    assert tool.DECLARED_PART == {
        source_fetch.CONFIG_TYPE: source_fetch.PATH_PARAM,
        source_fetch.OP_TYPE: source_fetch.CMD_PARAM,
    }, tool.DECLARED_PART
    assert tool.CACHE_SUFFIX == source_fetch.CACHE_SUFFIX, tool.CACHE_SUFFIX
    assert tool.SHAPE_ANSWERED == source_fetch.EXPORT_TYPE, tool.SHAPE_ANSWERED

    for shape, declared in REQUESTS:
        request = _request(shape, declared)
        name = tool.entry_name(shape, declared)
        assert name == request.cache_name(), (shape, declared, name, request.cache_name())
        assert tool.canonical(shape, declared) == request.canonical(), (
            shape,
            declared,
            tool.canonical(shape, declared),
        )
        if declared:
            assert declared not in name, (declared, name, "the name is the hash, not the path it declares")

    blocks, _skipped = tool.assemble(FIXTURES_DIR)
    export = _request(source_fetch.EXPORT_TYPE, "")
    for fixture, block in blocks:
        # The prolog states one fact per line, so the name inside it is read as the line the tool stated.
        stated = block.split("Entry name: ")[1].split("\n")[0]
        assert stated == export.cache_name(), (fixture, stated, "the block names the entry the record reads")


def test_the_identity_rule_carries_no_credential():
    """The identity reaches the request URL and nothing else (`docs/ARCHITECTURE.md` §3), so the tool's identity rule
    takes no credential, and no identity it states can carry one. The request shape is read through `ApiRequest`, the
    owner, so the pin states no field rule of its own."""
    for function in (tool.canonical, tool.entry_name, tool.prolog):
        assert "key" not in inspect.signature(function).parameters, (function.__name__, inspect.signature(function))
    for shape, declared in REQUESTS:
        identity = tool.canonical(shape, declared)
        assert "key=" not in identity, identity
    assert not any("key" in field for field in tool.DECLARED_PART), tool.DECLARED_PART
    assert not any("key" in field.lower() for field in tool.ENVELOPE_FIELDS), tool.ENVELOPE_FIELDS
    assert "key" not in set(inspect.signature(source_fetch.ApiRequest).parameters), "no key field"


# --- 4. The envelope data, held against the response check ---------------------


def test_the_envelope_data_agrees_with_the_response_check_through_the_door(tmp_path):
    """The envelope data is measured through the fetch layer, not through wording: the bytes the tool builds from its
    success values are bytes the response check accepts for the request the tool names, and the same content read
    under the tool's error status value is refused by the same check. The error half fills no name, no code value and
    no detail value, so the tool has no error bytes to print, which is what the rule that the detail values can
    change between releases asks for.
    """
    fixture = corpus_fixtures()[0]
    content = ET.parse(FIXTURES_DIR / fixture).getroot()
    success = tool.render(content).encode()
    # Each read gets its own cache directory, so the pin reads the bytes through the door and not a cached entry the
    # same pin wrote for the same request.
    source = source_fetch.fetch(
        _request(source_fetch.EXPORT_TYPE, ""),
        tmp_path / "success",
        producer=lambda *_a, _d=success: _d,
    )
    assert source is not None, "the door accepted the success half"
    assert source.origin.name == tool.entry_name(source_fetch.EXPORT_TYPE), (
        "the record names the entry the tool computes for the same request",
    )

    error = success.replace(
        f'{tool.ENVELOPE_SHAPE["status_field"]}="{tool.ENVELOPE_SHAPE["success_status"]}"'.encode(),
        f'{tool.ENVELOPE_SHAPE["status_field"]}="{tool.ENVELOPE_SHAPE["error_status"]}"'.encode(),
        1,
    )
    try:
        source_fetch.fetch(
            _request(source_fetch.EXPORT_TYPE, ""),
            tmp_path / "error",
            producer=lambda *_a, _d=error: _d,
        )
    except source_fetch.SourceFetchError as refused:
        assert tool.ENVELOPE_SHAPE["error_status"] in str(refused), refused
    else:
        raise AssertionError("the response check accepted a response stated as the error half")

    for field in ("error_field", "error_code", "detail_value"):
        assert tool.ENVELOPE_SHAPE[field] == "", (field, "the error half names the field and fills no value")


# --- 5. Content survives the envelope -----------------------------------------


def test_the_content_survives_the_envelope_for_every_accepted_fixture(tmp_path):
    """The builder is the envelope plus content, so the response bytes it prints read through the door as the fixture
    it read: the tree the door holds is the fixture's tree, and the entry the door writes is the name the tool
    computed. The prolog is the comment a committed file carries, not part of the response bytes the door reads, so
    this pin reads the response bytes alone. No test calls a network, and no committed file is written.

    The tree is held as content rather than as bytes, so the indentation the envelope adds is not part of the
    comparison.
    """
    before = {path.name: path.read_bytes() for path in sorted(FIXTURES_DIR.glob("*.xml"))}
    for path in sorted(FIXTURES_DIR.glob("*.xml")):
        if tool.refusal_reason(path) is not None:
            continue
        response = tool.render(ET.parse(path).getroot()).encode()
        # One cache directory per fixture, so each read goes through the producer and not through an entry the same
        # pin wrote for the fixture read before it.
        source = source_fetch.fetch(
            _request(tool.SHAPE_ANSWERED, ""),
            tmp_path / path.stem,
            producer=lambda *_a, _d=response: _d,
        )
        assert source is not None, path.name
        assert _tree(source.root) == _tree(ET.parse(path).getroot()), (path.name, "the content is the fixture's tree")
        assert source.origin.name == tool.entry_name(tool.SHAPE_ANSWERED), (path.name, source.origin.name)

    # The content is a copy, so a run cannot change the fixture it read.
    assert {path.name: path.read_bytes() for path in sorted(FIXTURES_DIR.glob("*.xml"))} == before


# --- 6. The generator, not a pin, and the run ---------------------------------


def test_the_tool_writes_no_file_so_the_response_set_stays_the_set_the_pins_read():
    """The tool prints the bytes it assembles, so no run can grow the committed response set or change the corpus the
    golden set reads. Piece 17B is the piece that commits response files."""
    source_text = TOOL_PATH.read_text(encoding="utf-8")
    assert not [
        line for line in source_text.splitlines() if "write_text" in line or "write_bytes" in line or "open(" in line
    ], source_text

    before = {path.name: path.read_bytes() for path in sorted(RESPONSES_DIR.glob("*.xml"))}
    corpus_before = {path.name: path.read_bytes() for path in sorted(FIXTURES_DIR.glob("*.xml"))}
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        tool.main()
    assert {path.name: path.read_bytes() for path in sorted(RESPONSES_DIR.glob("*.xml"))} == before
    assert {path.name: path.read_bytes() for path in sorted(FIXTURES_DIR.glob("*.xml"))} == corpus_before
    assert before, "the response set the pins read is not empty, so the comparison is not two empty sets"


def test_the_tool_takes_no_command_line_path_so_it_reads_only_the_committed_files():
    """The run reads the committed corpus through the path `tests/conftest.py` builds, so the set a run reads is the
    set the pins read, and no argument can point the tool at a file outside it, which is the pattern the fixture
    assembler keeps (`docs/ARCHITECTURE.md` §1.1)."""
    assert "argv" not in TOOL_PATH.read_text(encoding="utf-8"), "the tool reads no argument"
    assert inspect.signature(tool.main).parameters == {}, inspect.signature(tool.main)
    assert tool.FIXDIR == FIXTURES_DIR, (tool.FIXDIR, "the tool reads the committed corpus")


def test_two_runs_on_the_committed_set_answer_the_same_bytes():
    first = tool.assemble(FIXTURES_DIR)
    second = tool.assemble(FIXTURES_DIR)
    assert first == second, "the assembly is deterministic"


def test_the_run_prints_one_block_per_accepted_fixture_and_one_line_per_fixture_it_skipped():
    """The run states what its read rule decided, in the read order, and prints the blocks on stdout. Each block is
    the committed-file shape: the declaration, then the prolog that names the identity, the entry name, the fixture
    the content came from, and the doc-derived label, then the response bytes the door reads."""
    with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
        tool.main()
    blocks, skipped = tool.assemble(FIXTURES_DIR)
    assert err.getvalue().splitlines() == [f"skipped {name}: {reason}" for name, reason in skipped], err.getvalue()

    printed = out.getvalue()
    assert printed == "".join(block for _name, block in blocks), "the blocks are printed in the read order"
    for fixture, block in blocks:
        assert block.startswith(tool.XML_DECLARATION), (fixture, block[:40])
        prolog_text, body = block[len(tool.XML_DECLARATION) :].split("-->", 1)
        lines = prolog_text.splitlines()
        assert lines[0].startswith(f"<!-- {tool.DOC_LABEL}"), (fixture, lines[0])
        assert lines[1] == f"     Request identity: {tool.canonical(tool.SHAPE_ANSWERED)}", (fixture, lines[1])
        assert lines[2] == f"     Entry name: {tool.entry_name(tool.SHAPE_ANSWERED)}", (fixture, lines[2])
        assert f"Content comes from {fixture}" in prolog_text, (fixture, prolog_text)
        body = body.lstrip("\n ")
        assert body.startswith("<response "), (fixture, body[:60])
        content = ET.parse(FIXTURES_DIR / fixture).getroot()
        assert body == tool.render(content), (fixture, "the response bytes are the block")
    assert tool.SHAPE_ANSWERED == source_fetch.EXPORT_TYPE, tool.SHAPE_ANSWERED
