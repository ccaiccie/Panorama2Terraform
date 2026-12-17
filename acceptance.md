# Acceptance — the address `value` row, the drift-scan pair

The first of the three pieces the decisions of 2026-12-16 unlock (`to-do.md`).

The address `value` is one parse key the run prints under four names, one per declared type: the emitter
maps the entry's address type to the v2 attribute it prints under — `ip_netmask`, `ip_range`,
`ip_wildcard` or `fqdn` — and the pinned provider schema declares exactly those four at the block's top
level for `panos_address` and no `value`. The comparison table holds no row for the key today, so the
scan compares it by the same name: a v1-shaped state entry, which holds `value`, compares, and a
v2-shaped entry, which holds one of the four names, does not. The decision of 2026-12-16 takes the
set-of-names row: `STATE_PROPERTY_NAMES` holds the four printed names as one set for the `value` parse
key, and the scan compares the run's `value` against whichever of the four the state entry holds. This
piece lands the row and the scan read of it, and nothing else moves.

## The decision this plan reads

The decision is recorded in `backlog.md` and the piece is named in `to-do.md`; the entry leaves
`backlog.md` with the landing, because the decision is then held by the table, the scan and §3.2 of
`docs/ARCHITECTURE.md`. The choice over the scan reading the entry's declared type: that option routes
through the emitter's mapping and states a second name-mapping site beside the table, and the table is
the one mapping rule the scan reads.

## What changes

### `src/state_coverage.py`

- The row, first, the keys reading alphabetically:

```text
    "panos_address": {"value": frozenset({"fqdn", "ip_netmask", "ip_range", "ip_wildcard"})},
```

  A row value is one name, as today, or a frozenset of the names one parse key is printed under. The
  frozenset matches the module's style, and a set compares equal to a frozenset, so the measurement
  equality the pin reads holds.
- `state_name_for` answers the table row as it stands — a name or a frozenset — and the key itself where
  the table has no row; the docstring states both.
- `drift_properties` reads the row as a tuple of names, sorted for determinism, and compares the run's
  value against each name the state entry holds. One name reads exactly as today: the tuple is the one
  name and the comparison is the same comparison.
- Rule 3 of the module header states the set row and the scan read of it, and the table comment states
  the row shape and the one shape left that the measurement cannot write as a pair, the tag text.

### `tests/test_state_coverage.py`

- The constants: `MEASURED_TYPES_WITH_DIFFERING_PAIRS` 2→3 and `MEASURED_TABLE_ROWS` 4→5, and the dated
  comment block gains the sentence that the address `value` row landed 2026-12-16 and the differing map
  holds the four names as one set for the key.
- `test_the_table_rows_are_the_measured_pairs`: the differing map maps a key the run prints under more
  than one name to a frozenset, and the per-row schema assertions read a set row as one name per member.
  The docstring's counts move to the measured set the constants hold.
- The no-row pin moves with the piece:
  `test_a_parse_key_the_run_prints_under_four_names_has_no_row` becomes
  `test_a_parse_key_the_run_prints_under_four_names_holds_the_four_names_as_one_row` — the measurement
  still reads the four names from the run on `tests/fixtures/address_objects.xml`, the row holds them as
  one set, and `state_name_for` answers the set as it stands.
- `test_no_module_holds_a_second_mapping_from_a_parse_key_to_an_attribute_name`: the AST read
  recognizes the frozenset and set literal shape and records one hit per name, and the table comparison
  expands a set row into one tuple per name.
- One pin joins the drift group, built in-test the way the stack-keying pin builds its entry, because
  the committed state document holds v1-shaped `panos_address` entries — `value` and `type` attributes
  and none of the four names:
  `test_the_value_row_compares_against_whichever_name_the_state_entry_holds`. It runs
  `tests/fixtures/address_objects.xml`, reads one built entry that holds `ip_netmask` at a value the run
  does not match, and asserts the drift item names the parse key, the compared name and the two values.

### The documents

- `docs/ARCHITECTURE.md` §3.2: the drift passage states the set row and the scan read of it, and the
  counts move to the measured set — 49 matrix rows, 35 types reach a pair, three types hold a row, five
  rows, 16 rows reach no field — and the backlog reference names the one shape left, the tag text. The
  §7 limits clause names the name or the names the table gives. The passage carries no copied row
  wording, the rule check 7 reads.
- `backlog.md`: the address `value` decision entry closes, the piece fills it. The tag and site-record
  entries stay, they are the open pieces.
- `to-do.md`: the piece bullet leaves, and the section states the piece is landed and two stay open.

## What does not change

- The committed drift bytes. The committed state fixture holds `value` on its `panos_address` entries, so
  today the scan compares `value` by the same name and the two sides hold the same value; after the piece
  the row holds the four names and the state entry holds none of them, so the key is not compared. Either
  way no drift item, and the drift expectations in the test set pass unchanged.
- `DRIFT_RULE` and `drift_line`: the rule states the table gives the state name and a mapped pair prints
  both names, and the line reads the finding item `(key, name, run, state)` as it does today — a value-row
  item prints `value as ip_netmask (...)`. Neither wording moves.
- No fixture, golden, emitter, matrix row or provider-schema move. No new console line and no new report
  section.

## Acceptance criteria

1. `STATE_PROPERTY_NAMES` holds the `panos_address` row as the four names in one frozenset for the
   `value` parse key, and `state_name_for` answers the row as it stands.
2. The scan compares a run's `value` against whichever of the four names the state entry holds: the new
   pin's built entry holds `ip_netmask` at a value the run does not match, and the drift item is
   `("value", "ip_netmask", "10.1.1.10/32", "10.1.1.11/32")`.
3. The moved pin measures the four names from the run and the row as one set; the measured-pairs pin
   reads the row as the measured set at the constants 3 and 5; the AST pin reads the set row and the
   table agrees with the hits name for name.
4. The committed-fixture drift expectations pass unchanged, and the full suite exits 0 with the one new
   pin: 2062 passed, 4 skipped.
5. `ruff check .` and `ruff format --check .` are clean at the pinned 0.17.6 binary, the worktree reads
   121 files, and `python3 tools/check_documents.py` prints `Every document agrees with measurement.`
6. No work id names the piece in any code comment, docstring or printed string.
7. After the merge: `to-do.md` holds the two open pieces, `backlog.md` holds no entry for the address
   `value` gap, and `agent-status.md` records the gate.

## References

- The decision: `backlog.md` (until this series lands) and `to-do.md`.
- The emitter mapping: `_address_type_attribute` in `src/panorama_to_terraform.py`.
- The measurement: `tests/test_state_coverage.py` group 7 and `docs/ARCHITECTURE.md` §3.2.
- The state shapes: `tests/fixtures/state_workspace.json` (the v1-shaped entries) and the pinned
  provider schema (the four names, and no `value`).

## Which document checks go green when

- The planning commit: every check is green. The plan names the two pin names it writes without the
  claim format, which reads `` `tests/<module>.py::name` ``, and the tracking files hold no claim for
  either name yet.
- After the code commit: check 1 reads two findings, planned and explained here — `to-do.md` and
  `backlog.md` still cite the pin the code commit renamed — and every other check is green. The
  tracking files follow in the documents commit, the way the 14E pass planned its red between commits.
- After the documents commit: every check is green; the rewrites add no claim the tree does not
  define and no count.