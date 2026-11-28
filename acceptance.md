# Acceptance criteria

This file carries the record for the current task. Completed piece records live in the git history. The epic
records stay as pointers: Epic 13's rules are in `docs/INPUT_SHAPES.md`, and Epic 14's criteria are not restated
here because that epic still has open pieces in `to-do.md` and its decisions are in `docs/IMPORT_BINDING.md` §2.

## Piece, the shape-word commit coupling gets its owner statement (`docs/CODEBASE_ASSEMBLY.md` §9)
(the current task, main, 2026-11-27)

The `backlog.md` entry "The shape-word change moves two pins in the same commit has no owner statement". The two
pins are `tests/test_variables.py::test_the_declaration_set_is_the_names_the_run_named` and
`tests/test_variables.py::test_a_variable_block_is_sensitive_when_the_table_marks_its_name_reference_only`. The
owner that states the rule is `docs/CODEBASE_ASSEMBLY.md` §9. This piece writes the rule wording at that owner,
takes the measurement the entry says is missing, and updates the index. No pin body changes, no test module body
changes, and no `src/` file changes, so no pin count and no test module count move.

Measured before writing, against the two pins and the table code:

- Both pins read a shape word through `src/resource_mapping.py` `VALUE_VARIABLES`, the table that owns the words,
  by comparing each row with the constants that table states (`REFERENCE_ONLY` and `OPERATOR_SUPPLIED`), so each
  pin holds no name list of its own and the coupling rule names `VALUE_VARIABLES` as the owner of the words the
  two pins read.
- The two pins do not read `resource_mapping.SHAPE_WORDS`. That set is the word set of the three routing shape
  tables, and the pin that reads it as a set is
  `tests/test_protocol_object.py::test_value_shape_is_the_reader_inverse_for_every_shape_word`, which compares its
  own sample dict with it. So a word the set does not already use moves that pin alone, and it moves neither of
  the two pins the entry names.
- The helper both pins read, `tests/test_variables.py::_reference_names`, states `string_list` as a string
  constant, so that one word is read outside `SHAPE_WORDS`. The rule written at §9 therefore states what the code
  does, and the entry's name for the word set is reported as a finding rather than written as a rule.

### Criteria

1. The rule is stated once, at the owner `docs/CODEBASE_ASSEMBLY.md` §9, in the shortest wording that states it:
   a change to the word one of that table's rows states moves both pins in the same commit, because both read the
   word through the table and neither states a name list. The wording names the two pins and the owner, and it
   names the pin that reads the routing word set `SHAPE_WORDS` as the pin that moves when that set changes.
2. The measurement is offline: add a word to `SHAPE_WORDS` that no row uses, run the two pins, then change one
   row's word and run the two pins again. The two pins move in the same change only in the second case. Every
   change the measurement makes is reverted, and no temporary file is committed.
3. No pin body and no test module body is changed, and no new pin is added, because the piece is the owner
   statement plus the measurement.
4. `docs/WATCHED_RULES.md` §16 links to the owner statement instead of stating the rule, and the entry is removed
   from the §23 open list, because the rule now has its owner statement.
5. The `backlog.md` entry closes, so its record lives in the git history; the bullet is removed from the open
   list in `to-do.md`. `docs/README.md` is unchanged: the table row that names `WATCHED_RULES.md` as the index
   already covers the rule.
6. Plain wording (`docs/WRITING_RULES.md` rule 6), no test count in a document (rule 2, check 5), no restated
   input shape table row (rule 1, check 7), no architectural or tactile metaphor, no marketing voice, and no
   emoji. The exact phrases checks 4 and 6 read in `docs/ARCHITECTURE.md` and `README.md` are not disturbed.
7. Every test-name claim names a name the module defines (rule 3, check 1). The two pin names are read from the
   module before being written.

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
