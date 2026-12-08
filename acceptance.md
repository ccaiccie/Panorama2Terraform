# Acceptance — the tracking markdown is cleared of completed work and the documents are brought up to date

Current task: a documents and claims pass, taken 2026-12-04, in the `tracking-cleanup` worktree. It changes no rule
and no test behaviour: the only files it writes are the tracking markdown, the documents, three wordings the tree
contradicts (the `src/resource_mapping.py` header comment, the `src/sanity_checks.py` docstring for
`check_profile_blocks`, the `src/panorama_to_terraform.py` report comment, and the `tests/test_certificate_blocks.py`
module docstring), so no golden byte moves and no pin moves. The pass reads the tracking markdown
(`PLAN.md`, `to-do.md`, `backlog.md`, `agent-status.md`) and the documents, and removes what the git history already
holds. It also closes the two documentation findings the last review recorded in `backlog.md`.

The rules this pass works under, read from `DRAFT.md` and their owner documents:

- `DRAFT.md` rule 11: epic, phase, feature and task information is removed from the markdown after the epic or phase
  is complete, so a completed piece record lives only in the git history.
- `backlog.md` header: completed work is not recorded there; the git history and the owner document hold it.
- `docs/ARCHITECTURE.md` §1.1: the layout rule, each index names every file under it.
- `DRAFT.md` rule 13: a work id belongs in the planning files and the commit message, and not in a code comment, help
  text, or anything the binary prints. The pass writes no work id, so it moves no work-id line; the lines that
  already carry one are left to the `backlog.md` pass.

## Acceptance criteria

1. `PLAN.md` holds no completed epic record. Epic 17 is complete, so its planning section is removed; the
   `Current State` section keeps only what the tree holds today.
2. `PLAN.md` holds no completed phase or piece record for an epic that is still open. Epic 14 and Epic 18 keep their
   planning record and the open decisions; the landed phase and piece detail is removed.
3. `to-do.md` holds no completed piece record. The Epic 18 pieces that landed, the closed process-debt items, and the
   closed rule-record paragraphs are removed; the open pieces and the open decisions stay.
4. `to-do.md` names this pass as the current feature, with the pieces it writes, and keeps the open Epic 14 pieces
   and the feature-sized items that stay blocked.
5. `agent-status.md` is blanked for the new task and then holds the status of this pass: what was removed, the
   measurements the pass read, and what the next agent works on. No rule wording is stated there.
6. `backlog.md` keeps no closed entry. Each entry that states a finding as closed is removed, because the git history
   and the owner document hold it, and each entry that stays names its owner.
7. The two gate-check tables — `README.md` §Post-run sanity gate and `docs/USAGE_GUIDE.md` §Post-run sanity gate —
   name every gate rule `src/sanity_checks.py` (`CHECK_ORDER`) holds, in the order it holds them, so the two
   `backlog.md` findings this pass closes are removed from `backlog.md`.
8. Every claim the pass leaves or writes agrees with the tree: no document, header comment, code comment or test
   docstring calls an emitted container report-only, no document or comment states a shape-table count the code
   contradicts, no document names a test the test set does not define, and every per-unit `.tf` file the print site
   writes is named by the file enumerations that list the unit set. The pass writes no work id; the work ids already
   on lines it does not rewrite are left for the `backlog.md` pass.
9. `check_documents.py` reads no document for a test count, so the pass states no test count in the documents; the
   measurements stay in `agent-status.md`.
10. Gate, measured single-threaded: `ruff check .` reports no finding, `ruff format --check .` reports no finding,
    `python3 tools/check_documents.py` reports no finding, and `python3 -m pytest -p no:cacheprovider` exits 0 with
    the same pin count as before the pass. `tests/golden` is unchanged.
11. The commit is in the conventional-commits style, names the pieces, and the worktree is not merged: the merge is
    part of the review (`REVIEW.md`).
