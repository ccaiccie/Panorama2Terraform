# Acceptance criteria — Epic 18, the log forwarding profile container emitted

Current task: Epic 18, the decisions recorded at `docs/ARCHITECTURE.md` §4.13 and the measurements recorded in
`agent-status.md`. Piece 18A changes no `src/` file and no `tests/` file, so no golden byte moves. The criteria below
are the criteria for the whole epic, so each piece is measured against them as it lands. This file states only the
criteria for this task and holds no rule, per `docs/WRITING_RULES.md` rule 3.

## Criteria

1. Every provider fact is read offline against the pinned provider through `tests/conftest.py` (`declared_provider`),
   in a workspace built in `/tmp/opencode` with the provider cache copied in, never in the repository root, and
   single-threaded. The provider source at `/home/ryan/external/terraform-provider-panos` is read for the validators
   the schema JSON cannot state. Each measurement names the binary that answered it and its time, and no measurement
   file is committed.
2. The attribute set for `panos_log_forwarding_profile` is recorded as data, one part per level, through
   `terraform providers schema -json`: the field names, the shape word each level reads as, and what the data source
   answers for the same level.
3. Each level the provider reads as exactly one answers the pair — more than one of its alternatives refused, and none
   refused — and the answer is recorded as the `selects` data the row will state. A level that answers only the path
   fault states no `selects`, so the record states an absence only where a level answered the fault, and every level
   under this container answered the pair.
4. The field-name rule for this container is the `-` spelling rule with no exception map, recorded as the decision
   that the table states no exceptions, and the answer for the `actions` field is that its element is `actions`, so no
   `backlog.md` entry stays open for this container.
5. The row set, the row scope, the entry row against the rows under it, the block, the file the blocks print in, the
   gate rule name and its `CHECK_ORDER` position, the container row destination, the matrix row, `EMITTED_TYPES`,
   `LOCATION_SCHEMA`, and the report section that stops printing are recorded at their owners, each as the decision
   the code will read, and each names its pin only where that pin already exists.
6. The fixture that shows the shape is recorded as the fixture extended in place, with one entry that states one
   alternative per choice level, and the printed-set pins the fixture-writing piece must move are recorded as
   measurements. No document states a count for the golden set or the corpus set.
7. Whether a data source mirrors the type is recorded through the `DATA_SOURCE_SCHEMA` pin and the `LOCATION_SCHEMA`
   pin, so both tables are read as they are today.
8. The pieces that read these decisions land the table as data, the parse reading the body through it, the print, the
   goldens that move with them, the gate rule with one pin per finding, and the pins that read the container row, the
   matrix row, the property scan and the report section. The documents name each new pin when it lands.
9. Gate, measured single-threaded on the tree that holds this work: `ruff check .` reports no finding with the pinned
   `ruff==0.17.6`, `ruff format --check .` reports no finding, `python3 tools/check_documents.py` reports no finding,
   and `python3 -m pytest -p no:cacheprovider` passes. No golden byte moves, because no `src/` rule changed.
10. The tracking markdown is updated: `agent-status.md` records the position and the measurements, `to-do.md` closes
    18A and keeps the remaining pieces, and `backlog.md` gains no row, because the open finding this piece read is
    answered by the measurement.
11. The commit is one commit in the conventional-commits style, with the sub-feature completion history in the body,
    and nothing is pushed.
