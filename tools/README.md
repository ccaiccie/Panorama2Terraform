# Tools Index

The layout rule is in [`../docs/ARCHITECTURE.md`](../docs/ARCHITECTURE.md) §1.1: `tools/` holds the developer
scripts, and this file is the index that names every document under it. No script here is part of the converter,
so none uses the `src/` import rule: `build_kitchen_sink.py` imports no tool module, and `check_documents.py`
imports no tool module either, because it reads the tool's tables through `ast` and reads the license split
through `git blame` and `git show` at the commit the document names. `build_api_responses.py` imports no tool
module either, so it states the rules it applies as data — the documented envelope shape, the request identity,
and the F3.8 read rule — and `tests/test_build_api_responses.py` holds each of those statements against its owner
in `src/`.

| File | What it is for |
|---|---|
| [quick_start.sh](quick_start.sh) | Runs the committed sample input from `../examples/` and prints the reports. It asks for `--validate` and `--tflint` when those binaries are present, a behavior `docs/USAGE_GUIDE.md` §Quick start script owns. It resolves `src/` and `examples/` from the repository root, so it runs from any directory |
| [build_kitchen_sink.py](build_kitchen_sink.py) | Assembles the fixture corpus into one merged tree and prints it. It writes no file, so `../tests/fixtures/kitchen_sink.xml` stays the record the golden set reads |
| [build_api_responses.py](build_api_responses.py) | Assembles API response bytes from the documented envelope shape, stated as data, plus content read from the corpus fixtures, and prints them. It writes no file, so `../tests/responses/` stays the set the pins read. It names each response by the key-free identity hash `../src/source_fetch.py` computes for the request the response answers, and it reads a fixture when the F3.8 input rule accepts it, so a hostile fixture is skipped by rule and not by name |
| [check_documents.py](check_documents.py) | Prints the document-review findings: a pin claim that names a name the module does not define, a document table that disagrees with the code table, the license counts that disagree with `git blame` at the commit the document names, with the two whole-set counts, the notice count and the `src/` module count, and each notice's file total read at that same commit, the wording checks the test set no longer holds, an entry that `README.md` §Testing names more than once, a document that states a test count, and a document that restates a row of the input shape table instead of linking to it — four consecutive words of a row's line inside a quotation or a code span, or six consecutive words anywhere. It is a document review and not a pin (`docs/WRITING_RULES.md` rule 4), and the test set does not read it. CI runs it as its own step, in the job `docs/GATE_AND_CI.md` names, so a finding fails that step. It reads only the standard library and writes no file |

## What the checks read

Check 1, check 5, check 6 and check 7 read the fixed set `tools/check_documents.py` builds: the root `README.md`, the
two instruction files (`DRAFT.md` and `REVIEW.md`), the four index directories, the tracking markdown, and the two
`.github/` templates. So a file the project ignores is not one of the documents those checks read, and check 3 reads
the tracked files at the commit `docs/LICENSING.md` names. The pin that holds the index rule reads the markdown names
across the whole tree, so an ignored markdown file enters the set that pin reads. Which set a pin sweep reads is
stated at its owner, `docs/GATE_AND_CI.md` "The tool pins and their owners", so this index names the owner and states
no rule of its own.

## The rule the fixture assembler keeps

- The tool is a generator, not a pin. `../tests/fixtures/kitchen_sink.xml` is the record that the golden set
  and the corpus pins read, and the record is curated by hand, so the tool prints the tree it assembles and
  writes no file.
- The tool reads a fixture when the F3.8 input rule accepts it. A fixture that declares a DTD, or that the
  parse cannot read, is hostile input: it exists to trip the refusal, so it is not material for a merged
  corpus, and the tool skips it by rule, not by name. The tool states the DTD check itself, because `tools/`
  imports no tool module, and `tests/test_build_kitchen_sink.py` pins that the tool's decision agrees with
  `xml_input` for every committed fixture.
- The record is the result, so the tool never reads it as an input.
- The merge rule: an entry merges with the entry of the same name; a leaf with text always appends; another
  element merges with the element of the same tag, or appends. `tests/test_build_kitchen_sink.py` pins the
  rule, the read set, and that two runs answer the same bytes.
- The tool takes no command-line path, so it reads only the committed files, and its direct `ET.parse` call
  stays accepted (the F3.8 decision).

## The rule the response builder keeps

- The tool is a generator, not a pin. `../tests/responses/` is the set the pins read, so the tool prints the bytes
  it assembles and writes no file: a run changes neither the response set nor the corpus it reads.
- The documented envelope shape is stated as data: the response element, the status field, the code field, the
  result element that holds a successful call's content, and the error fields. The rule that the detail values
  inside the error field can change between releases means the shape names those fields and fills no value, so the
  tool prints a success response and states no error name and no error code value. The code-to-name table is a
  decision `../backlog.md` records as declined, so the tool states no table of codes.
- The success code value is the value `../src/source_fetch.py`'s response check reads, stated as data because
  `tools/` imports no tool module. The pin holds the data against the check by measurement and not by wording: the
  bytes the tool builds from its success values are bytes the response check accepts for the request the tool
  names, and the same content read under the tool's error status value is refused by that check.
- The request identity is the host and the sorted params, and the entry name is the hash of that identity with the
  cache suffix, so the same request finds the same entry and the identity carries no credential. The tool states
  that rule as data, and `tests/test_build_api_responses.py` pins that every part of it agrees with
  `../src/source_fetch.py`, the owner, so the tool cannot name a response by an assembled path.
- The read rule is the F3.8 input rule read on committed bytes, stated again here because a tool imports no tool
  module, and the pin holds the tool's decision against `xml_input` for every committed fixture, so a hostile
  fixture is skipped by rule and not by name. A committed response is not corpus material, so the tool reads the
  corpus and never the response set, and it names no fixture in its source.
- Each block the run prints is the committed-file shape: the declaration, then the prolog that states the request
  identity, the entry name, the fixture the content came from, and the doc-derived label, then the response bytes.
  The run prints one block per accepted fixture, in the read order, and one line for each fixture its read rule
  skipped, so a run states what it decided.

Run the quick start from the repository root:

```bash
bash tools/quick_start.sh
```

Assemble the corpus into a temporary file, so the record stays as the committed fixture:

```bash
python3 tools/build_kitchen_sink.py > /tmp/merged.xml
```

Assemble response bytes for the content the committed corpus holds, so the response set stays the set the pins
read. The response set grows only from a file a person writes from these bytes:

```bash
python3 tools/build_api_responses.py > /tmp/responses.xml
```
