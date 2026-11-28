# Acceptance criteria

This file carries the record for the current task. Completed piece records live in the git history. The epic
records stay as pointers: Epic 13's rules are in `docs/INPUT_SHAPES.md`, and Epic 14's criteria are not restated
here because that epic still has open pieces in `to-do.md` and its decisions are in `docs/IMPORT_BINDING.md` §2.

## Piece, the two license counts read at the named commit
(the current task, main, 2026-11-27)

The `backlog.md` entry "Two license counts are read from the working tree, which the document says they are not",
and the entry it settles, "The notice set is not pinned". The piece changes one check in
`tools/check_documents.py` and the document it reads, `docs/LICENSING.md`. No `src/` module changes and no test
module body changes, and no pin is added: the notice set is read by a document check, and a wording check is not
a pin (`docs/WRITING_RULES.md` rule 4).

### Criteria

1. The notice count and the `src/` module count in check 3 are read at the commit `docs/LICENSING.md` names
   (`ac7609e`) through `git ls-tree` and `git show`, not from the working tree, so the two whole-set counts read
   the same way as the per-file counts, which already read at that commit through `git blame` and `git show`.
2. Both measurements are recorded, and the document states the numbers the commit measures at the commit it
   names. Measured 2026-11-27: at `ac7609e` the commit measures 4 notices in 22 `src/` modules, and the working
   tree measures 4 notices in 25 modules. The document states 4 of 25, so it is corrected to 4 of 22, and the
   sentence that says the counts are the working tree is corrected to state that the check reads them at the
   commit. The check and the document must not be made to agree by changing which one is honest.
3. The count in the notice section that names the modules with no notice agrees with the commit: 22 minus 4 is
   18 at `ac7609e`, so the stated 20 is corrected to 18.
4. No test pin is added for the notice set: the check reads it at the commit, so the two entries close without a
   pin, and `docs/LICENSING.md` keeps no pointer to a closed `backlog.md` entry.
5. The tool stays standard-library only, writes no file, and runs offline; `tools/README.md` states what check 3
   reads.
6. The two `backlog.md` entries close, so their record lives in the git history; the closed item is removed from
   the open list in `to-do.md`; the `docs/WATCHED_RULES.md` §23 row that names the entry is removed, because the
   rule now has its owner statement in `docs/LICENSING.md`; and `agent-status.md` records the status and the
   measurements.
7. Plain wording (`docs/WRITING_RULES.md` rule 6), no test count in a document (rule 2, check 5), no restated
   input shape table row (rule 1, check 7), and every test-name claim names a name the module defines (rule 3,
   check 1).

### Gate measurement

Run single-threaded, in one process, with no parallel plugin:

1. `ruff check .` clean at `py310` with the 120-character line length.
2. `ruff format --check .` clean on the measured file count.
3. `python3 tools/check_documents.py` reports no finding.
4. `python3 -m pytest -p no:cacheprovider` exits 0 with the measured pass and skip counts.

The baseline this piece starts from is the previous piece's measurement, 2026-11-27: 1,897 passed and 4 `tflint`
skips, so 1,901 pins in 55 test modules, `ruff format --check .` clean on 115 files, and no document finding. No
pin changes, so no pin count should move; if a count moves, it is recorded as a measured number. `tflint` is
absent on this machine, so the four `tflint` pins skip.
