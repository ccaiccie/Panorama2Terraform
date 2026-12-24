# Acceptance — the offline research pass

The pass the user approved after the `workid-pass` merge: record the offline facts F3.5 and Epic 13
were waiting on, with no live target. The research material is the provider source checkout at tag
`v2.0.15`, its pinned pango module, the Palo Alto Networks administration documentation, and the
committed corpus.

## Criteria

1. **Every answer sits at its owner.** The rulebase value string and the two rule shapes
   (`position`, import id) are recorded where the gating rules live: `backlog.md` (the rulebase
   entry, the Epic 13 and Epic 14 open-fact entries), `docs/IMPORT_BINDING.md` §2 decision 7,
   `docs/API_CONVERSION_PATH.md` §4, `docs/API_DOCUMENTATION_AND_MOCKS.md`, `docs/INPUT_SHAPES.md`
   §5, `PLAN.md` and `to-do.md` gate wording.
2. **Superseded readings are named as superseded, not erased.** The 2.0.14 binary-literal reading of
   the rulebase strings keeps its sentence with the superseding measurement beside it, so the history
   of the fact reads true.
3. **Live facts stay live.** The position a live rulebase holds, the serials, the built-in name
   table, and a committed sample bundle stay in `backlog.md`; the pass records what is decidable
   offline and claims nothing else.
4. **The gate is green.** `tools/check_documents.py` reports every document agrees with measurement,
   and the full suite passed on the tree the merge produced (exit 0, no failures, no skips).

## Out of scope

- Decision 7 itself: the pass records the facts the decision reads and leaves the taking to the
  planning step that writes piece 14B.2.
- Any live-target work, per the user's instruction.
