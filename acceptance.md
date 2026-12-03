# Acceptance criteria — piece 14B.3, the read-through order for a bound unit

Current task: piece 14B.3, Epic 14, writable on decision 8 (`docs/IMPORT_BINDING.md` §2, taken 2026-12-02):
no name carries both shapes and the emitted set wins, so the `data` block shape reaches only the names
outside the run. The piece is pins and the generated `README.md` wording; no `src/` rule moves, because the
order already holds at the reference rule.

This file states only the criteria for this task and holds no rule, per `docs/WRITING_RULES.md` rule 3.

## Criteria

1. The order is measured on committed material, not asserted: a run that declares a read-through scope and
   marks a unit as bound writes both files for that unit, and a reference inside that unit resolves an
   emitted name to the resource block and a name outside the run to the `data` block.
2. The absence is measured across the accepted corpus: for every fixture the read rule accepts, the entry
   names in the `data` shape and the entry names in the resource shape share nothing, and the pin asserts the
   corpus produced both shapes so the measurement is not an empty comparison.
3. The entry name for each shape is read through its owner: the block reader in `sanity_checks`, the entry
   name field for the two block shapes, and `import_blocks.decode_id` for the import shape. No pin builds a
   second reader or states a row shape.
4. The pair a pin declares is built through `tests/conftest.py` (`record_rows` and `declaration_pairs`), so no
   pin states the pair shape or the argument shape.
5. The generated `README.md` wording for a run that is both bound and read-through is held as fixed text at
   the generated template: the file-inventory line for `imports.tf`, and the read-through label, with the
   block count read as the blocks the run wrote. No pin reads a markdown document.
6. The pins run offline: no network, no binary, no live fact, and no pin reads `tools/`.
7. The documents that name the pins name pins that exist: the decision entry at `docs/IMPORT_BINDING.md` §2,
   the read-through rule set at `docs/ARCHITECTURE.md` §4.7, and the `README.md` §Testing entry for the module.
8. `tools/check_documents.py` reports no finding, `ruff check .` reports no finding, `ruff format --check .`
   reports no finding, and `pytest` passes on the tree with the pinned versions, run single-threaded.
9. No golden byte moves, because no golden holds a `README.md` and no rule in `src/` changed.
10. The tracking markdown is updated: `agent-status.md` records the position and the gate measurement,
    `to-do.md` closes the piece and names the next one, and `backlog.md` keeps the built-in name table as the
    open condition for the half that covers names outside the run.
11. The commit is one commit in the conventional-commits style, and the root holds no measurement file.
