"""Maintenance tool: assemble API response bytes from the documented envelope shape plus corpus content, and print them.

The tool is a generator, not a pin (`docs/ARCHITECTURE.md` §1.1): it writes no file, so the committed response set
stays the set the pins read. Piece 17B is the piece that commits response files, so this run prints the bytes for a
person to redirect (`docs/API_DOCUMENTATION_AND_MOCKS.md` §3 Option A).

Three rules, stated once here:

1. The documented envelope shape, stated as data. The pages `docs/API_DOCUMENTATION_AND_MOCKS.md` §6 names state that
   the response element carries the status field and the code field, that a successful call holds its content in the
   result element, that an error call holds the error field in place of the result element, and that the detail values
   inside the error field can change between releases, so the shape names the fields and fills no detail value. The
   documented code-to-name table is an open decision in `backlog.md`, so the tool states no error name and no error
   code value, and the success code value is the value the fetch layer's response check already reads, stated here
   because `tools/` imports no tool module.
2. The identity rule, stated as data: the request identity is the host and the sorted params, and the entry name is
   the SHA-256 hex of that identity with the cache suffix, so the same request finds the same entry and the identity
   carries no credential. `tools/` imports no tool module, so the tool states the rule as data here and
   `tests/test_build_api_responses.py` pins that every part of it agrees with `source_fetch.py`, the owner.
3. The read rule is the F3.8 input rule read on committed bytes: a fixture that declares a DTD, or that the parse
   cannot read, is hostile input, so the tool skips it by rule and not by name, and the tool names no fixture in its
   source. The same rule `tools/build_kitchen_sink.py` states, stated again here because a tool imports no tool
   module, and `tests/test_build_api_responses.py` pins that the tool's decision agrees with `xml_input` for every
   committed fixture. A committed response is not corpus material, so the tool reads the corpus and not the response
   set.

The tool assembles content for the whole-config export shape, because a corpus fixture is that shape's content as a
whole. The other two accepted shapes name content inside a response — the element a command names, which a live
target states, and the one element a path names, which a fixture holds inside its tree rather than as a response — so
the tool computes the entry name for all three shapes from the data and prints content for the export shape only.
Pieces 17B and 17C are the pieces that decide what content a committed response file holds.

The run prints one block per accepted fixture, in the read order: the declaration, the prolog comment that states the
request identity, the entry name, and where the content came from, then the response bytes. One line per skipped
fixture goes to stderr, so a run states what its read rule decided. Two runs on the committed set answer the same
bytes, and a run writes no file, so the committed response set stays the set the pins read.

Run it from the repository root and redirect the bytes to a file:

    python3 tools/build_api_responses.py > /tmp/responses.xml
"""

import hashlib
import sys
import xml.etree.ElementTree as ET
import xml.parsers.expat as expat
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
FIXDIR = REPO_ROOT / "tests" / "fixtures"

# The host the identity hashes, so a run can print an entry name. A committed response names the host its own request
# states, so this is the host the run prints for, not a rule about a target.
HOST = "panorama.test"

# The documented envelope shape, stated as data, with the fields the pages `docs/API_DOCUMENTATION_AND_MOCKS.md` §6
# names. The error half fills no name and no value: the error name and the error code belong to the code-to-name
# table, which `backlog.md` keeps open, so the tool can print a success response and names the error fields only.
ENVELOPE_FIELDS = (
    "response_element",
    "status_field",
    "code_field",
    "result_element",
    "error_field",
    "success_status",
    "error_status",
    "success_code",
    "error_code",
    "detail_value",
)
ENVELOPE_SHAPE = {
    "response_element": "response",
    # The documented status field, in the spelling the response element carries it in.
    "status_field": "type",
    "code_field": "code",
    # The documented response holds a successful call's content in this element.
    "result_element": "result",
    "error_field": "",
    "success_status": "success",
    "error_status": "error",
    # The value the fetch layer's response check reads, stated here because `tools/` imports no tool module.
    "success_code": "0",
    "error_code": "",
    # The rule that the detail values can change between releases, so the shape fills none.
    "detail_value": "",
}

# The three accepted request shapes and the part each shape declares, stated as data for the same reason.
SHAPE_PARAMS = {
    "export": (("type", "export"), ("category", "configuration")),
    "config": (("type", "config"), ("action", "get")),
    "op": (("type", "op"),),
}
DECLARED_PART = {"config": "path", "op": "cmd"}
CACHE_SUFFIX = ".xml"

# The shape the tool assembles content for: a corpus fixture is that shape's content as a whole.
SHAPE_ANSWERED = "export"

# The label a documented response carries, so a pin reads the bytes as the shape half and not as a live value.
DOC_LABEL = "doc-derived, pending live verification"

# The committed-file shape, stated as data: the declaration, then the prolog comment, then the response bytes, which
# is the order the committed response files hold and the order the door can read. The declaration is not part of the
# envelope, so the door reads only the response part.
XML_DECLARATION = '<?xml version="1.0"?>\n'


class _DtdFound(Exception):
    """The prolog scan found a DOCTYPE declaration."""


class _PrologDone(Exception):
    """The prolog scan stopped at the root element start tag, where a DTD cannot legally appear."""


def refusal_reason(path: Path) -> str | None:
    """Why the tool does not read one fixture, or None when its read rule accepts it.

    The two F3.8 checks, read on the committed bytes. The size check has nothing to protect on a committed fixture,
    so the tool states the DTD check and the parse. The DTD check asks the parser, so a `<!DOCTYPE` inside a comment
    is not a refusal, and the tool cannot import `xml_input` (`docs/ARCHITECTURE.md` §1.1).
    """
    data = path.read_bytes()
    parser = expat.ParserCreate()

    def on_doctype(doctype_name, *_rest):
        raise _DtdFound(f"the file declares a DTD for '{doctype_name}'")

    def on_start_element(*_args):
        raise _PrologDone

    parser.StartDoctypeDeclHandler = on_doctype
    parser.StartElementHandler = on_start_element
    try:
        # isfinal=False: a truncated prolog is not a fault here, because the parse reports the same fault
        # with its position.
        parser.Parse(data, False)
    except _PrologDone:
        pass
    except _DtdFound as found:
        return str(found)
    except expat.ExpatError:
        # The prolog is not well-formed XML. Say nothing here; the parse below reports the same fault.
        pass

    try:
        ET.fromstring(data)
    except ET.ParseError as error:
        return f"the parse cannot read it: {error}"
    return None


def canonical(shape: str, declared: str = "") -> str:
    """The request identity the entry name hashes: the host and the sorted params, no credential."""
    params = dict(SHAPE_PARAMS[shape])
    part = DECLARED_PART.get(shape)
    if declared and part:
        params[part] = declared
    query = "&".join(f"{key}={value}" for key, value in sorted(params.items()))
    return f"{HOST}?{query}"


def entry_name(shape: str, declared: str = "") -> str:
    """The cache entry name the record reads as `cache_entry`: the hex of the identity, with the suffix."""
    return hashlib.sha256(canonical(shape, declared).encode("utf-8")).hexdigest() + CACHE_SUFFIX


def prolog(fixture: str, shape: str, declared: str = "") -> str:
    """The block comment a committed response file carries: one line for the label, one line for the identity, one
    line for the entry name, and one line for where the content came from, so a person can reopen the bytes from the
    file alone. The identity and the name are stated as the value itself, with no punctuation after them, so a pin
    reads each line as the fact it states."""
    return (
        f"<!-- {DOC_LABEL}.\n"
        f"     Request identity: {canonical(shape, declared)}\n"
        f"     Entry name: {entry_name(shape, declared)}\n"
        f"     Content comes from {fixture}, read through the F3.8 input rule. A committed response\n"
        "     is not corpus material. -->\n"
    )


def render(content: ET.Element) -> str:
    """The response bytes in the shape the committed set holds: the response element with the two documented fields,
    and the content inside the result element.

    The success half only, because the error half names no name and fills no value, so the tool cannot print an error
    response. The content is a copy, so a run cannot change the fixture it read. The shape names no part here, because
    all three accepted shapes put the content in the result element; what a shape names is the content itself, which
    the tool does not invent.
    """
    element = ET.Element(
        ENVELOPE_SHAPE["response_element"],
        {
            ENVELOPE_SHAPE["status_field"]: ENVELOPE_SHAPE["success_status"],
            ENVELOPE_SHAPE["code_field"]: ENVELOPE_SHAPE["success_code"],
        },
    )
    held = ET.SubElement(element, ENVELOPE_SHAPE["result_element"])
    held.append(ET.fromstring(ET.tostring(content)))
    ET.indent(element, space="  ")
    return ET.tostring(element, encoding="unicode", xml_declaration=False) + "\n"


def assemble(fixdir: Path) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
    """The response blocks for the fixtures the read rule accepts, in read order, and the fixtures it skipped."""
    blocks: list[tuple[str, str]] = []
    skipped: list[tuple[str, str]] = []
    for path in sorted(fixdir.glob("*.xml")):
        reason = refusal_reason(path)
        if reason is not None:
            skipped.append((path.name, reason))
            continue
        block = XML_DECLARATION + prolog(path.name, SHAPE_ANSWERED) + render(ET.parse(path).getroot())
        blocks.append((path.name, block))
    return blocks, skipped


def main() -> int:
    blocks, skipped = assemble(FIXDIR)
    for name, reason in skipped:
        print(f"skipped {name}: {reason}", file=sys.stderr)
    for _fixture, block in blocks:
        print(block, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
