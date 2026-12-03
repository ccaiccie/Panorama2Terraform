# Acceptance criteria — piece 17B, the edge responses

Current task: piece 17B, Epic 17 (`docs/API_DOCUMENTATION_AND_MOCKS.md` §3 Option A, §4 requirement 1, 2 and 3, §5).
The piece commits the refusal shapes as files in `tests/responses/`, moves the pins that measure those shapes from the
bytes strings they build inside the test to the committed files, and holds the grown response set as data. No `src/`
rule moves, so the response check keeps accepting success code 0 only and states no error-code table
(`backlog.md`, the open decision).

This file states only the criteria for this task and holds no rule, per `docs/WRITING_RULES.md` rule 3.

## Criteria

1. The response set holds one file per refusal shape the response rule at `src/source_fetch.py` states: the failed
   response, the response with no `result` element, the `result` that holds more than one element, and the per-scope
   response whose element does not match its path. Each file keeps the committed-file shape the builder prints: the
   declaration, the prolog, then the response bytes.
2. Each new file is named by the key-free identity hash `source_fetch.ApiRequest.cache_name()` answers for the request
   the pins read for that shape, so no name carries a credential. A refusal file cannot be named by a request that
   already has an answered response, because one identity holds one response, so each refusal request is a request the
   pins read for its shape with no answered response. Each refusal request is outside the read set a path 2 run makes,
   so no run reads a refusal file and the path 2 pins read the same bytes as before.
3. Each new prolog names the harness, the request identity, the entry name as the file name, the refusal shape the file
   shows, and the content source, labelled doc-derived, not a measurement. The failed response holds one code value as
   the instance the pins read from the file; no error name and no code table is stated in the file or in `src/`, and
   the documented detail fields are not filled, because the documented rule is that they can change between releases.
   No new file names a live fact.
4. Every pin that measures one of the four shapes reads the committed bytes through the existing read path, the file
   read plus the injected producer, and stays offline. No pin states a reader of its own, and no pin builds bytes for a
   shape the set holds. A pin that measures the response check for a request other than the one that names the file
   reads the same committed bytes for its own request, because the check runs before the shape rule. One file shows one
   instance, so a branch the pins measure with more than one instance keeps its other instance as bytes the pin builds;
   the pins that measure a shape against another shape keep the content they build, because the set holds no cross-shape
   pair.
5. Pins added, each reading the set as data with no count stated in a pin or a document: the response set as the files
   the answered requests name plus the files the refusal requests name; each refusal file refused for the request that
   names it, through the door with an injected producer, with no cache entry written; each new prolog measured for the
   label, the identity, the entry name, the shape it shows, and the content source; and the join pin that measured a
   refusal reads the committed file through the existing read path.
6. The response set stays its own set: the scan and the fixture assembler never read it, the pins that read the printed
   fixture set are unchanged, and every file in the response set has a `response` root.
7. The documents that name pins name pins that exist: `docs/API_CONVERSION_PATH.md` §5 gains the refusal set with the
   pins it names, `README.md` names each new file through the root index and states no count for the set, and
   `README.md` §Testing names the refusal pins for the two modules. `docs/ARCHITECTURE.md` §1.1 keeps the response-set
   rule and names a pin that exists.
8. Gate, measured single-threaded on the tree that holds this work: `ruff check .` reports no finding with the pinned
   `ruff==0.17.6`, `ruff format --check .` reports no finding, `python3 tools/check_documents.py` reports no finding,
   and `python3 -m pytest -p no:cacheprovider` passes. No golden byte moves, because no `src/` rule changed.
   Measurements run in `/tmp/opencode` and no measurement file is committed.
9. The tracking markdown is updated: `agent-status.md` records the position and the gate measurement, `to-do.md` closes
   the piece and names 17C as the next one, `backlog.md` keeps the error-code data table as the open choice that no
   piece reads, and the baseline (2,005 pins in 57 test modules) is read as the start of the change.
10. The commit is one commit in the conventional-commits style, and nothing is pushed.

## The four files, and the request each one names

Each request below is a request the pins read for its shape, read through `source_fetch.ApiRequest`, so the file name
comes from the identity rule and not from a path the test assembles.

| Refusal shape | Request the pins read for it |
|---|---|
| the failed response | `panorama.test?action=get&path=vsys&type=config` |
| the response with no `result` element | `panorama.test?cmd=show interface summary&type=op` |
| `result` holding more than one element | `panorama.test?action=get&path=device-group/entry/Edge&type=config` |
| `result` holding an element another path names | `panorama.test?action=get&path=device-group/entry/Datacenter-FW&type=config` |
