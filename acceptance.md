# Acceptance criteria — piece 17A, the documentation-derived response builder

Current task: piece 17A, Epic 17 (`docs/API_DOCUMENTATION_AND_MOCKS.md` §3 Option A, §4 requirement 1 and 3, §5).
The piece is the tool script, the documented envelope shape stated as data, the pins that hold the builder's rules,
the `tools/README.md` index entry, and the module entry in `README.md` §Testing. The response set
(`tests/responses/`) is not grown here: piece 17B is the piece that commits response files, so no generated output
is committed.

This file states only the criteria for this task and holds no rule, per `docs/WRITING_RULES.md` rule 3.

## Criteria

1. The builder is a generator, not a pin: it imports no tool module (`tools/README.md`), it writes no file, and it
   prints the response bytes it assembles. A run changes no file in `tests/responses/` and no file in
   `tests/fixtures/`. It takes no command-line path, so it reads only the committed files.
2. The documented envelope shape is stated as data in the builder: the response element, the status field, the code
   field, the result element, the error field, the success values, and the rule that the detail values inside the
   error field can change between releases, so the shape names the fields and fills no detail value. The
   code-to-name table stays in `backlog.md`, so the builder states no error name and no error code value.
3. The envelope data is held against the wrapper decision by measurement, not by wording: the bytes the builder
   assembles from its success data are bytes the fetch layer accepts for the request the builder names, and the same
   content read under the builder's error status value is refused by the response check.
4. The builder names each response by the key-free identity hash `src/source_fetch.py` computes for the request the
   response answers, not by an assembled path. The pin reads the
   shape table, the declared parts, and the entry suffix through `source_fetch.py`, the owner, so the pin states no
   identity rule of its own, and the pin holds the agreement for each accepted request shape. The identity carries no
   credential: the builder takes no credential argument and prints no `key=`.
5. The builder reads a fixture when the F3.8 input rule accepts it, states that rule itself because `tools/` imports
   no tool module, and the pin holds its decision agrees with `xml_input` for every committed fixture, so a hostile
   fixture is skipped by rule and not by name. The builder names no fixture in its source, and it reads the corpus
   and not the committed response set.
6. Content read from a fixture survives the envelope: for every accepted fixture, the response the builder prints
   reads through the door with an injected producer, and the tree the door holds is the fixture's tree.
7. The run is deterministic and states its read decisions: the run prints one response block per accepted fixture, in
   the read order, each block carrying the prolog that names the request identity, the entry name, the fixture the
   content came from, and the doc-derived label, and one line per fixture it skipped, in the read order. Two runs on
   the committed set answer the same bytes.
8. The pins read the tool through `importlib` on the path `tests/conftest.py` builds once, read the identity rule and
   the response check through `source_fetch.py`, call no network, and read no binary. No pin states a count.
9. The documents that name the pins name pins that exist: the `tools/README.md` index entry for the script, the
   `README.md` §Testing entry for the module, and the `docs/ARCHITECTURE.md` §1.1 entry for the builder's rule.
10. `tools/check_documents.py` reports no finding, `ruff check .` reports no finding with the pinned `ruff==0.17.6`,
    `ruff format --check .` reports no finding, and `python3 -m pytest -p no:cacheprovider` passes, run
    single-threaded. No golden byte moves, because no `src/` rule changed and no committed response file is added.
11. The tracking markdown is updated: `agent-status.md` records the position and the gate measurement, `to-do.md`
    closes the piece and names 17B as the next one, and `backlog.md` keeps the error-code data table as the open
    choice that no piece reads.
12. The commit is one commit in the conventional-commits style, and the root holds no measurement file.
