# Agent Status

## Current position (the `virtual-wire-emit` worktree, Epic 14 piece 14D, implementation done, 2026-12-09)

The worktree `virtual-wire-emit` is branched from main at `ae20ba5`. The main checkout at
`/home/ryan/external/Panorama2Terraform` is untouched, and nothing here is merged.

Pieces 14D.1 to 14D.5 are committed on this branch in four commits. The decision is the one the planning pass
took and is recorded in `acceptance.md`: the run keeps printing a virtual-wire unit as `panos_ethernet_interface`
with a `virtual_wire` block and emits no `panos_virtual_wire` for it. `panos_virtual_wire` maps to
`network/virtual-wire/entry`, the container this tool parses nowhere.

- 14D.1 records the decision at `docs/COVERAGE_MATRIX.md` §Testing methodology, with the provider measurement, and
  at the two places in `docs/RESOURCE_MAPPING.md` that called the choice open.
- 14D.2 states it in the virtual-wire unit loop comment and the mode comment in `src/panorama_to_terraform.py`, the
  `EMITTED_TYPES` network comment in `src/resource_mapping.py`, the module docstring of `tests/test_interfaces.py`,
  and the header comment of `tests/fixtures/interfaces_ethernet.xml`. No behaviour line changed.
- 14D.3 adds `test_the_virtual_wire_unit_prints_the_parent_interface_type` and
  `test_the_pinned_schema_names_no_type_for_a_virtual_wire_unit` to `tests/test_interfaces.py`: the first reads the
  run's block set, the second reads the pinned schema through the session fixtures in `tests/conftest.py`.
- 14D.4 closes the `nested-block` entry in `backlog.md`, adds one entry for each of the three readings the decision
  leaves open, and drops 14D from the open-piece list and the open-decisions paragraph in `to-do.md`.
- 14D.5 is this record.

## Gate measurement on this tree (2026-12-09, single-threaded)

Against the baseline the planning pass measured on this tree before the pieces:

- `/tmp/opencode/ruff17venv/bin/ruff check .` (ruff 0.17.6, the version `requirements.txt` pins; the binary on
  `PATH` is 0.16.10) prints `All checks passed!`. Unchanged from the baseline.
- `/tmp/opencode/ruff17venv/bin/ruff format --check .` prints `120 files already formatted`. Unchanged.
- `python3 tools/check_documents.py` prints `Every document agrees with measurement.` Unchanged.
- `python3 -m pytest -p no:cacheprovider` exits 0 over 58 test modules with 2,049 collected pins: 2,045 passed and
  4 skipped. The baseline was 2,047 collected, 2,043 passed and 4 skipped, in 7 m 35 s. The two added pins are the
  two 14D.3 writes. The 4 skips are the pins that run the `tflint` binary, which is absent on this machine. The run
  took 8 m 18 s (497.95 s in the pytest report, 8 m 48 s of wall time for the command). Terraform here is 1.16.2 at
  `/usr/bin/terraform`, and `terraform init` against the pinned provider succeeds offline.
- `git diff --stat tests/golden` prints nothing, and the golden set is the same 88 `.tf` files under the four
  cases. No golden regeneration command ran.

## What the run on the interfaces fixture prints, measured after the pieces

A run on `tests/fixtures/interfaces_ethernet.xml` into `/tmp/opencode/vwprobe-after` writes the same bytes as the
run measured before the pieces into `/tmp/opencode/vwprobe-before`, except the two lines of `SOURCE.txt` that record
the fixture's own size and sha256: 14D.2 lengthened the fixture header comment, and that record names the input
bytes. 5 `.tf` files, 2 data files, 7 resources, `virtual_wire = {}` for `ethernet1/3` and for `ethernet1/4.1`,
`tap = {}` for `ethernet1/5`, `comment = "Wire unit on ethernet1/4"` for the unit, the entry line
`captured: comment, mode, tag, type  [vsys1]`, the property line `20` and `0`, gate `PASS (0 FAIL, 2 WARN)` with the
same two round-trip facts, exit code 0, and `panos_virtual_wire` in no file the run writes. The container table
still prints `110 8` for its row count and its `nested-block` count, and `panos_virtual_wire` is absent from
`EMITTED_TYPES`, `LOCATION_SCHEMA`, `COVERAGE_MATRIX`, `NOT_EMITTED_TYPES` and `REPORT_ONLY_TYPES` (50, 50, 50, 1 and
4 rows) and present in `DATA_SOURCE_SCHEMA`.

## Phases left

Review of this worktree, repeating implementation and review until the review passes; the merge back to main is
part of the review (`REVIEW.md`). What the decision leaves open is recorded in `backlog.md`: the unit tag value and
the unit nesting reach no output, the corpus holds no `network/virtual-wire/entry` entry, and the level a live
Panorama export writes for a virtual-wire unit is a live-target fact.
