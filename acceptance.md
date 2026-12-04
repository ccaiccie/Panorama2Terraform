# Acceptance criteria — the instruction markdown splits into two files

Current task: the instruction markdown piece, the only piece for this commit, run in the `agents-instruction`
worktree. The instruction set is now two files: `DRAFT.md` for a drafting agent and `REVIEW.md` for a reviewing
agent, both present in the worktree as untracked files. `AGENTS.md` is removed from the working tree, and its
deletion is recorded in the commit. This file states only the criteria for this task and holds no rule, per
`docs/WRITING_RULES.md` rule 3.

## Criteria

1. Ownership, stated once: `DRAFT.md` owns the tracking markdown set (`PLAN.md`, `to-do.md`, `backlog.md`,
   `acceptance.md`, `agent-status.md`) and the rule that completed epic, phase, feature and task detail is removed
   from the tracking markdown after the work is committed. `REVIEW.md` owns the rule that drafting happens in a
   worktree and is reviewed separately before merging back. Both rules are already stated in the file that owns
   them, so neither instruction file is rewritten; every document that named `AGENTS.md` as an owner links to the
   file that owns the rule.
2. `AGENTS.md` is deleted from the working tree, and the deletion is in this commit.
3. `README.md` §Repository layout names `DRAFT.md` and `REVIEW.md` as the instruction markdown, because the layout
   pin, `tests/test_layout.py::test_the_indexes_name_every_document_under_them`, reads the name of every markdown
   file in the tree, and the root index owns the root set that holds them.
4. Every current-state claim that names `AGENTS.md` names the file that owns the rule, in this same commit:
   `README.md` §Repository layout, `PLAN.md` §Current State, `docs/README.md` (the two rows that named it),
   `docs/WRITING_RULES.md` rule 9, `docs/WATCHED_RULES.md` §1, `docs/MULTI_RUN_CODEBASE.md` §3 rule 6,
   `docs/ARCHITECTURE.md` §1.1, `tools/README.md` §What the checks read, `tests/test_layout.py` (the docstring and
   the comment above `INDEXES`), `tests/test_write_path.py`, `src/write_path.py` rule 7, and the `MARKDOWN` and
   `DOCUMENT_MARKDOWN` sets in `tools/check_documents.py`, which name the two instruction files.
5. No pin body changes: the two pins this piece touches read names and the module source, so only the docstring,
   the comment and the developer script's sets change. The layout pin passes on the tree that holds the change, and
   it is the pin this piece moves by naming the two instruction files in the root index.
6. Wording is plain and literal, no metaphor (`docs/WRITING_RULES.md` rule 6), and no document states a test count
   (rule 2). The historical status entries that name `AGENTS.md` are left as they were written: they record what an
   earlier piece read, not the current owner of a rule, so only the current-state claims are corrected.
7. Gate, measured single-threaded on the tree that holds this work, run in the worktree: `ruff check .` reports no
   finding with the pinned `ruff` 0.17.6, `ruff format --check .` reports no finding,
   `python3 tools/check_documents.py` reports no finding, and `python3 -m pytest -p no:cacheprovider` exits 0. Each
   measurement is recorded in `agent-status.md`, and no measurement file is committed.
8. The tracking markdown is updated: `to-do.md` keeps a short record that the piece is complete, and
   `agent-status.md` records the position, the ownership decision and the measurements.
9. One commit in the conventional-commits style (`commit.md`), with a body that states what each instruction file
   owns and which documents and pins changed. The piece id appears only in the planning files and the commit
   message, and nothing in a code comment or in anything the binary prints names a work id. Nothing is pushed and
   nothing is merged back; the merge is part of the review.
