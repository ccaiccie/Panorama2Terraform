# Acceptance criteria — piece 17C, the doc-derived reads

Current task: piece 17C, Epic 17 (`docs/API_DOCUMENTATION_AND_MOCKS.md` §3 Option A, §4 requirement 2, §5). The piece
commits two response files in `tests/responses/` — the built-in place read and a rulebase-path read — and the pins
that read them through the harness. Each pin reads only the shape and names the live condition. No `src/` rule moves,
so the response check keeps accepting success code 0 only, the scope path definition keeps the place set it validates,
and no error-code data table appears (`backlog.md`, the open choice). The baseline is 2,009 pins in 57 test modules.

This file states only the criteria for this task and holds no rule, per `docs/WRITING_RULES.md` rule 3.

## Criteria

1. Two committed files, each named by the key-free identity hash `source_fetch.ApiRequest.cache_name()` answers for
   the request the pins read for it, so no name carries a credential. Both requests are answered requests, because
   the response rule and the shape rule accept them, and both have no answered file before this piece, so one request
   identity still holds one response:

   | Read | Request the pins read for it | File |
   |---|---|---|
   | the built-in place read | `panorama.test?action=get&path=predefined&type=config` | `tests/responses/521f6275e6288aea6cade597564895d1467414f0be36b01cf815e73ce80313a7.xml` |
   | the rulebase path read | `panorama.test?action=get&path=pre-rulebase&type=config` | `tests/responses/66a426ed75a948d0f3bf7003c2212b9e2d0a3f83c1b6b8809d9c42b5cf40c85a.xml` |

   The two requests are outside the read set a path 2 run makes: the run reads the membership lists, and the one scope
   path definition validates no place for a rulebase path, so a run reads neither file and the path 2 pins read the
   same bytes as before.

2. Each file keeps the committed-file shape the builder prints: the declaration, the prolog, then the response bytes.
   Each prolog names the harness, the shape it shows, the request identity that names the file, the entry name the
   file is held under, and the content source, labelled `doc-derived, pending live verification`. Each prolog names
   itself as harness bytes and as test material rather than corpus material.

3. The rulebase word inside the second identity is one doc-derived instance of the path segment, not the accepted
   value string: F3.5 keeps that value unverified, so the file closes the shape half — `result` holds the one element
   the path names, and inside it the entries are read in document order — and the value half stays gated on a live
   target. No rule in `src/` and no pin states the rulebase word as a place or as a rule, and `rule_data.RULE_ROW_FIELDS`
   keeps no rulebase column, held by `tests/test_rule_data.py::test_the_row_shape_is_the_declared_field_set`.

4. The built-in name table gets a home, and its names stay a live-target fact: the committed file holds the place
   shape with doc-derived entry names as an illustration, labelled as such in its prolog, and no pin reads one of
   those names as a built-in name table. The rule that a documented response is an illustration, not a measurement,
   is the pattern the committed device fact response follows
   (`tests/test_api_requests.py::test_the_committed_op_response_shows_one_shape_and_names_no_live_fact`).

5. Both files join the answered part of the set, as the data rows `tests/conftest.py::doc_derived_rows` states once
   (§1.1) for the two modules that read them, and `tests/test_api_requests.py::HARNESS` appends those rows, so the pin
   that reads the set as data reads three parts — the shape pair this file states, the doc-derived rows, and the
   refusal rows — states no size of the set, and compares the parts rather than holding a file list; the rows are
   appended, so the index the existing pins use stays valid. `README.md` names the new table.

6. Pins added, all offline and all reading the two files through the existing read path (the file read plus the
   injected producer, both built once in `tests/conftest.py`), each naming the live condition in its test name or
   docstring, and each reading a rule through its owner instead of stating one:

   - the prolog of each doc-derived file, measured for the label, the shape it shows, the identity, the entry name,
     and the content source;
   - the built-in place read: the envelope, `result` holding the one element the path names, read through
     `source_fetch.names_element`, the place read through `container_coverage.is_scope_path` and
     `container_coverage.PREDEFINED_PLACE`, and the entry naming read through `xml_input.ENTRY_SEGMENT`;
   - the rulebase path read: the same envelope and element rule, the answer `container_coverage.is_scope_path` gives
     for the path that names the file, so the join has no index entry to read it against, and the entries inside read
     in document order through `entry_coverage.EntryLedger.entries()`, in an order the pin measures as the file's own
     order rather than a name order.

   No pin asserts a value a live target states, no pin states a path shape or a shape rule of its own, and no pin
   builds bytes for a shape the set holds.

7. The response set stays its own set: the scan and the fixture assembler never read it, the pins that read the
   printed fixture set are unchanged, and every file in the response set has a `response` root.

8. The documents that name pins name pins that exist: `docs/API_DOCUMENTATION_AND_MOCKS.md` §4 shows the rulebase
   rows and the built-in name table row as shape half closed with a committed response and value half still on the
   live target; `docs/API_CONVERSION_PATH.md` §4 keeps the facts blocked and §5 names the new pins; `README.md` names
   each new file in the root index with no count for the set and names the new pins in §Testing; `docs/README.md`
   names the doc-derived label rule at its owner. No document states a count for the set.

9. Gate, measured single-threaded on the tree that holds this work: `ruff check .` reports no finding with the pinned
   `ruff==0.17.6`, `ruff format --check .` reports no finding, `python3 tools/check_documents.py` reports no finding,
   and `python3 -m pytest -p no:cacheprovider` passes. No golden byte moves, because no `src/` rule changed.
   Measurements run in `/tmp/opencode` and no measurement file is committed.

10. The tracking markdown is updated: `agent-status.md` records the position and the gate measurement, `to-do.md`
    closes the piece and, with Epic 17 complete, keeps no Epic 17 piece list and names the next open item, and
    `backlog.md` keeps the two value halves gated on a live target and the error-code data table as the open choice
    that no piece reads.

11. The commit is one commit in the conventional-commits style, and nothing is pushed.
