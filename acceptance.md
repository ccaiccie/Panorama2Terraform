# Acceptance criteria

This file carries the record for the current task. Completed piece records live in the git history. The epic
records stay as pointers: Epic 13's rules are in `docs/INPUT_SHAPES.md`, and Epic 14's criteria are not restated
here because that epic still has open pieces in `to-do.md` and its decisions are in `docs/IMPORT_BINDING.md` §2.

## Piece, the plan check's cache fact gets its owner statement (`docs/ARCHITECTURE.md` §4.6)
(the current task, main, 2026-11-27)

The `backlog.md` entry "The plan check's cache fact is stated inside a pin body, so no document states it". The
fact is that a check which runs a plan writes its own cache inside the directory it ran on, which is what keeps
the pinned corpus run clean. The owner that states it is `docs/ARCHITECTURE.md` §4.6. This piece writes the rule
wording at that owner and updates the index. No pin body changes, no test module body changes, and no `src/`
file changes, so no pin count and no test module count move.

Measured before writing: no document states the cache fact. Its only statement is the comment inside the pin
that runs the check, `tests/test_write_path.py`, so the wording written here is the first statement of the rule
and not a second statement of a rule. The piece writes no new pin that reads the cache directory itself, because
the piece is the owner statement and not a pin; the copy rule stays a test-set fact held by the pin, read through
it as a link (`docs/WRITING_RULES.md` rule 4).

### Criteria

1. The rule is stated once, at the owner `docs/ARCHITECTURE.md` §4.6, in the shortest wording that states it: the
   cache the plan check writes sits inside the unit directory it ran on, not at the codebase root. The wording is
   read from `src/sanity_checks.py` `check_terraform`, which runs `terraform init` with the working directory set
   to the directory it is given, and from the pin, so it states what the code and the pin do and not an
   interpretation.
2. The statement names the pin that holds the copy rule,
   `tests/test_write_path.py::test_the_plan_check_runs_on_one_directory_per_unit`, and the copy rule stays a
   test-set fact held by that pin. No pin body is changed and no new pin reads the cache directory itself.
3. `docs/WATCHED_RULES.md` §12 names the owner statement instead of recording an open finding, and the entry is
   removed from the §23 open list, because the rule now has its owner statement.
4. `docs/README.md` is changed only if the owner table needs the change. The table row that names
   `WATCHED_RULES.md` as the index already covers this rule, and the rule's owner section is not named there
   separately, so the piece is measured to change nothing in that file.
5. The `backlog.md` entry closes, so its record lives in the git history; the bullet is removed from the open
   list in `to-do.md`.
6. Plain wording (`docs/WRITING_RULES.md` rule 6), no test count in a document (rule 2, check 5), no restated
   input shape table row (rule 1, check 7, which reads four-word and six-word windows, so no row's wording is
   copied), no architectural or tactile metaphor, no marketing voice, and no emoji. The exact phrases checks 4 and
   6 read in `docs/ARCHITECTURE.md` and `README.md` are not disturbed; check 3 reads `docs/LICENSING.md` and this
   piece changes no license count.
7. Every test-name claim names a name the module defines (rule 3, check 1).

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
