# Acceptance — the work-id pass

The repo-wide pass `backlog.md` names: `DRAFT.md` rule 13 keeps a work id in the planning files and the commit
message, and out of a code comment, help text, and anything the binary prints. The measurement it quotes (1,822
lines over `src/` and `tests/`) shows the rule cannot be satisfied inside a product piece, so this pass satisfies
it repo-wide, outside the planning markdown.

## Criteria

1. **No work id outside the planning files.** A work id is an `F<n>.<n>` feature id, an `Epic <n>`, `piece <n>`,
   `Phase <n>`, or `AC-<n>` reference. After the pass, none appears in any file the planning markdown is not:
   `src/`, `tests/` (Python modules, fixtures, responses, goldens), `tools/`, `examples/`, and `.github/`. The
   planning markdown (`PLAN.md`, `backlog.md`, `to-do.md`, `agent-status.md`, `acceptance.md`, `README.md`,
   `DRAFT.md`, `REVIEW.md`, `docs/`, and the root index) keeps them, because the rule puts them there. The one
   exception `docs/WRITING_RULES.md` rule 5 states: a feature id written as a name. A test function name carries
   the id in underscore form (`test_..._the_f3_9_scope_rule`), and a docstring that points at such a test names
   it; `DRAFT.md` rule 13's forbidden list is comments, help text, and binary output, and a name is none of
   those.
2. **Each rewritten line still states its rule.** A parenthetical citation `(F7.8)` leaves the sentence whole. A
   leading label `F5.2: the cached export` leaves the label's text, capitalized. A line where the id is the
   sentence's subject is rewritten to state the rule without the id, and where the rewrite needs a pointer it
   names the owner document, per `docs/README.md`'s ownership table. No line is left grammatically broken.
3. **The binary's output changes only by the id.** The `.tf` comments and `description` strings lose the id and
   keep their wording. The four golden cases are regenerated from the tool after the emitter change, so the
   golden set equals the bytes a run writes, and the golden pin passes on the new bytes.
4. **The pins that read an id string are rewritten to a marker without one.** The refusal-response marker
   (`F8.4 offline harness`) becomes the harness's name without the id, in the response bytes and in the three
   pins that read it. The source-fetch pin that reads `F5.4` from an error message reads the rule's wording
   instead. No pin is dropped and no new pin is added.
5. **The gate is green after the pass.** The full test suite passes with no failure and no new skip, the ruff
   check and format gates are clean, and `tools/check_documents.py` reports every document agrees with
   measurement. The suite runs with `TF_PLUGIN_CACHE_DIR` set, as the last measurement ran it.
6. **The work sits on a branch in a worktree, unmerged.** The commits follow `commit.md`, and the review merges.

## Out of scope

- The planning markdown keeps its work ids; this pass does not touch `docs/` wording beyond what criteria 2 and
  the backlog entry require.
- No behavior change of any kind: the pass is wording only, and the golden regeneration proves the output changed
  by the id and nothing else.