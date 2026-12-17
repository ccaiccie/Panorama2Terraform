# Acceptance — the tag row, the `description` key and the emitter fallback

The second of the three pieces the decisions of 2026-12-16 unlock (`to-do.md`).

The tag text is one key the matrix row declares and no output fills: `parse_tags` stores the tag text
only as `comments`, the pinned provider schema declares `comments` as the tag text and no `description`,
and the emitter reads the text as `tag.get("comments") or tag.get("description")`, so the fallback half
is dead code — the only feeder of the row is `parse_tags`, and no fixture entry states a `description`.
The decision of 2026-12-16 drops the `description` key from the `panos_administrative_tag` row, and the
fallback leaves with it in the same change, which the matrix's maintenance duty requires. This piece
lands the row, the emitter read, the two comments that name the shape, and the two pins that read the
row's properties, and nothing else moves.

## The decision this plan reads

The decision is recorded in `backlog.md` and the piece is named in `to-do.md`; the entry leaves
`backlog.md` with the landing, because the decision is then held by the matrix row, the emitter and the
measurement. The choice over keeping the fallback: a fixture would state a field the documented shape
never carries, and the drift scan has no state attribute to pair the key against even if the parse
filled it.

## What changes

### `src/resource_mapping.py`

- The `panos_administrative_tag` row's `properties` drops `description`, and the row reads
  `("color", "comments", "disable_override")`. The row's other seven fields do not move.

### `src/panorama_to_terraform.py`

- `generate_tags` reads the tag text as `tag.get("comments")` alone; the `or tag.get("description")`
  half leaves, and the comment above it states the parse stores the text in `comments`.
- The method docstring states the v2 schema uses comments for the tag text, and the v1 name
  parenthetical leaves, because the code no longer reads either v1 name.
- The F4.4 comment above `emit_disable_override` does not move: the row still names the flag property
  and the tag text is still the entry's descriptive field.

### `src/state_coverage.py`

- The table comment drops the sentence that names the tag text as the one shape left the measurement
  cannot write as a pair: the row no longer declares the key, so no shape is left. The address `value`
  sentence stays as it stands.

### `tests/test_property_coverage.py`

- `test_the_scan_cannot_see_a_field_the_parse_stored_empty`: the row assertion reads the three
  properties, the docstring's measurement names the three declared properties the emitter reads, and
  the two comments drop the `description` clause. The blind side the pin holds does not change: the
  parse kept `color` with a value for `web` and stored `comments` and `disable_override` as `None`,
  and the finding set stays empty.
- `test_the_pair_answer_inherits_the_blind_side_the_scan_states`: the read-record assertion names the
  three keys, and the docstring's measurement moves from four fields to three.

### The documents

- `docs/ARCHITECTURE.md` §3.2: the sentence that records the tag text as the one shape left leaves.
  The counts do not move — 49 matrix rows, 35 types reach a pair, three types hold a row, five rows,
  16 rows reach no field — because the tag row reaches a pair through the properties that remain and
  the removed key was never a holder in the measurement.
- `backlog.md`: the tag decision entry closes, the piece fills it. The site-record entry stays, it is
  the open piece.
- `to-do.md`: the piece bullet leaves, and the section states the two pieces landed and one stays open.

## What does not change

- The committed bytes. No fixture entry states a `description` on a tag — `parse_tags` never fills the
  key — so the emitter prints the same blocks, the goldens are unchanged, and no fixture follows,
  because a fixture would state a field the documented shape never carries.
- The drift scan: the scan compares only a property the row declares and the run captured, and the run
  never captured `description`, so the key was never compared and the scan reads the same items after
  the row loses it. No state fixture holds a tag entry, so no drift expectation moves.
- The measurement constants: the tag row reaches a pair through `comments` and `disable_override`
  before and after, so the 49/35/16/3/5 counts hold and the comparison table gains no row.
- No new pin: the two pins that read the row's properties move with the change, and the pins that read
  the matrix as data (`tests/test_coverage_matrix.py`, the parity pin, the measured-pairs pin) hold the
  new shape without a move. The suite keeps 2062 passed, 4 skipped.

## Acceptance criteria

1. The `panos_administrative_tag` row declares `("color", "comments", "disable_override")`, and
   `generate_tags` reads the tag text through `comments` alone.
2. The two moved pins read the three-key shape: the row assertion, the read-record assertion, and the
   docstring measurements name three.
3. The full suite exits 0 with no pin added or removed: 2062 passed, 4 skipped.
4. `ruff check .` and `ruff format --check .` are clean at the pinned 0.17.6 binary, the worktree reads
   121 files, and `python3 tools/check_documents.py` prints `Every document agrees with measurement.`
5. No work id names the piece in any code comment, docstring or printed string.
6. After the merge: `to-do.md` holds the one open piece, `backlog.md` holds no entry for the tag
   `description` gap, and `agent-status.md` records the gate.

## References

- The decision: `backlog.md` (until this series lands) and `to-do.md`.
- The emitter: `generate_tags` and `emit_disable_override` in `src/panorama_to_terraform.py`.
- The parse: `parse_tags` in `src/panorama_to_terraform.py`, which fills `comments` and no `description`.
- The measurement: `tests/test_property_coverage.py` groups 2 and 3 and `tests/test_state_coverage.py`
  group 7.

## Which document checks go green when

- Every check is green at every commit, and the red the address piece carried between the code commit
  and the documents commit does not repeat here: this piece renames no pin, so no document claim moves,
  and no tracking file cites a pin this piece moves. The matrix-table check reads the six fields the
  row keeps, the wording check's required phrases sit outside the removed sentence, and the removals
  add no count the count rule reads.