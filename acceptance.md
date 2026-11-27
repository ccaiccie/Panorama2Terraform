# Acceptance criteria

This file carries the record for the current task. Piece 14B.1 is committed at `336671a`, so its record lives in the
git history and is not restated here. The epic records stay as pointers: Epic 13's rules are in
`docs/INPUT_SHAPES.md`, and Epic 14's criteria are not restated here because that epic still has open pieces in
`to-do.md` and its decisions are in `docs/IMPORT_BINDING.md` §2.

## Piece, the watch list, in `docs/WATCHED_RULES.md`
(the current task, main, 2026-11-27)

A documents-only piece. No `src/` file changes and no test module body changes, except that the index pin reads the
new document through the root index. The name was taken by the operator on 2026-11-27 as `docs/WATCHED_RULES.md`, so
the piece writes the document under that name. The shape the piece follows is `docs/GATE_AND_CI.md`: short numbered
sections, each naming the pin that holds the rule or stating that no pin holds it, and links to owners instead of
restatements.

### Criteria

1. The document is named by `docs/README.md`, which
   `tests/test_layout.py::test_the_indexes_name_every_document_under_them` holds, and it is in the owner table of the
   same index, in the shape `docs/GATE_AND_CI.md` uses.
2. It holds one entry for each watched rule that `agent-status.md` stated, in the shortest wording that identifies the
   rule, and each entry is a link: the owner document section or the `src/` module that already states the rule, and
   the pin that holds it where a pin exists. The document restates no rule, so it is the links.
3. Each entry is classified as one of three kinds, and the kind is recorded:
   - an owner already states the rule, so the entry links to the owner and the pin;
   - `agent-status.md` was the only statement, so the entry names the owner that states it now and records where the
     statement landed, or the rule stays in `backlog.md` as an open finding with the reason it cannot move without
     restating another owner;
   - the rule is a test-set fact with no `src/` module owner, so the test module that states it is named as its owner
     and the document says so. The three named test-set facts are the fixture-assembler rule, the corpus-scan rule,
     and the cycle-fixture rule.
4. Every pin name written exists in the test module, read through check 1. A rule with no pin is stated as a rule no
   pin holds. Helper names are accepted by check 1 because it collects every `FunctionDef` and top-level assignment.
5. No document states a test count (`docs/WRITING_RULES.md` rule 2, check 5), and the piece records each count that
   moves as a measured number.
6. No entry restates a row of the input shape table (check 7): four consecutive words of a row inside a quotation or
   a code span, or six consecutive words in prose, is a restated row. The document links to `src/input_shapes.py`.
7. Plain wording: ASD-STE100 sentences, no architectural or tactile metaphor, no marketing voice, no emoji.
8. `agent-status.md` keeps only status, links and recorded measurements, so its watch section becomes links and the
   rules move out of it.
9. `docs/WRITING_RULES.md` §What these rules do not cover names this document as its own owner, and
   `docs/GATE_AND_CI.md` §What this document does not cover names it as its own owner, so neither document keeps the
   watch list as an unowned item.
10. The `backlog.md` entry "Permanent rules have no owner document" closes, because both halves now have owners. The
    open findings stay recorded there, including the two lists that nothing ties together and the two license counts
    read from the working tree. The `docs/ARCHITECTURE.md` citation at the entry that reads the printed fixture set
    is corrected to §5, because §5 has no subsections.
11. `to-do.md` marks this piece complete, so its record lives in the git history, and keeps the open process-debt
    items as they stand.

### Gate measurement

Run single-threaded, in one process, with no parallel plugin:

1. `ruff check .` clean at `py310` with the 120-character line length.
2. `ruff format --check .` clean on the measured file count, which moves with the new markdown document.
3. `python3 tools/check_documents.py` reports no finding.
4. `python3 -m pytest -p no:cacheprovider` exits 0 with the measured pass and skip counts.

The numbers are recorded in `agent-status.md` after the run, and `tflint` is absent on this machine, so the four
`tflint` pins skip.
