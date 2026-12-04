# Acceptance criteria — Epic 18 piece 18B, the log forwarding table read as data

Current task: piece 18B. The decisions it reads are already recorded at `docs/ARCHITECTURE.md` §4.13 by piece 18A
(commit `e4a3e2d`), so this piece decides nothing; it lands the table as data, the parse that reads the container
through it, the print, the fixture, the goldens that move, and the pins. The gate rule `log_forwarding_blocks` is
piece 18C, so this piece writes no gate rule and changes no `CHECK_ORDER` row. This file states only the criteria for
this task and holds no rule, per `docs/WRITING_RULES.md` rule 3.

## Criteria

1. `LOG_FORWARDING_SHAPE` is the table as §4.13 records it: the eight rows of the element chain, the entry row being
   the container element, `localhost` and `panorama` as `block` fields of the `registration` row with no row under
   them, `selects` on the two choice rows and nowhere else, no exception map, `sensitive` empty on every row, and no
   `location` field. `LOG_FORWARDING_TABLE` is the object the parse and the print read it through, and its `rule`
   names the rule piece 18C writes.
2. `parse_log_settings` reads the path through the table and states no path of its own and no field name of its own,
   reads each entry as the object one resource block prints, and marks each entry once. It returns
   `{container path: the entries it holds}`, the same shape `parse_security_profiles` returns, so the summary line
   sums the values through `SUMMED_KEYS`; an entry the choice rule cannot state is marked for the report and is not
   put in the printed list.
3. The print writes one block per entry in `log_forwarding_profiles.tf`, in the entry row's order, and states no
   order rule of its own. A choice level prints the one key `selects` names, through the print rule that keeps a
   field the export stated nothing for out of the block. `location` is written by the placement rule and not from a
   row.
4. The report stops printing for this container in the same commit as the table, the matrix row, `EMITTED_TYPES`,
   `NOT_EMITTED_TYPES`, `LOCATION_SCHEMA` and the container row: the generator loses its `log_settings` argument, its
   log-forwarding section, and the guard term that read it, and `log_settings` joins `SUMMED_KEYS`.
5. `tests/fixtures/log_settings.xml` is extended in place with one entry that states one alternative for each choice
   level and the field names the `-` rule reaches, so no fixture joins or leaves the corpus and `CORPUS_ROWS` holds
   its counts. The goldens move only by the file the new print site writes, and no other golden byte moves.
6. The pins land in `tests/test_log_forwarding_blocks.py`, named once in `README.md` §Testing in the same commit: the
   table read as data through its owners, the row scope, the two choice rows, the spelling rule, the matrix row as
   the entry row, the parse read, the print, and the golden run for the container. The pins that read a shape owner,
   the matrix row, the report section and the fixture move in the same commit, and the document rows that said "no
   pin" name these pins. No pin holds a gate rule, because the rule does not exist yet: one pin reads the table's `rule` field as the name piece 18C writes the function under and states that `CHECK_ORDER` holds no log forwarding rule today.
7. Every count a pin holds is re-measured on the tree that holds this work and moved with it: the golden file set, the
   corpus read set, the record row counts, the gate counts, and the state coverage pair count. No document states a
   count.
8. Gate, measured single-threaded on the tree that holds this work: `ruff check .` reports no finding with the pinned
   `ruff==0.17.6`, `ruff format --check .` reports no finding, `python3 tools/check_documents.py` reports no finding,
   `python3 -m pytest -p no:cacheprovider` passes, and `terraform validate` runs against the pinned provider in a
   workspace built in `/tmp/opencode`, never in the repository root. Each measurement names the binary that answered
   it and its time; no measurement file is committed, and the counts are recorded only in `agent-status.md`.
9. The tracking markdown is updated: `agent-status.md` records the position and the measurements, `to-do.md` closes
   18B and keeps 18C, and `backlog.md` gains no row.
10. The commit is one commit in the conventional-commits style, with the sub-feature completion history in the body,
   and nothing is pushed.
