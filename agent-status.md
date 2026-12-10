# Agent Status

## Current position (Epic 14 piece 14D, merged into main at `12ccec7`, 2026-12-10)

The pass was drafted in the `virtual-wire-emit` worktree on top of main at `ae20ba5` and merged into main by
fast-forward on 2026-12-10, so main and the branch `virtual-wire-emit` name the same commits. The pass is seven
commits: `2732358` (status blanked), `9ff6998` (the plan), `b9dc2bb` (14D.1), `fed33e5` (14D.2), `fefb03d` (14D.3),
`a6368d2` (14D.4), `976be76` (14D.5). The review adds `ea560c1` and `f96ea39` (the two wording corrections),
`6eab282` (the status record this file holds), and `12ccec7` (the follow-up drafted in `to-do.md`). Nothing is
pushed: `origin/main` still names `ae20ba5`.

The worktree was detached HEAD when the review started; the review put it on the branch `virtual-wire-emit` at
`976be76` and moved it forward, and the worktree is removed now that the branch is merged. The measurements below
were taken on that tree, which is the tree `main` holds.
The decision is unchanged and stands: the run keeps printing a virtual-wire unit as `panos_ethernet_interface`
with a `virtual_wire` block and emits no `panos_virtual_wire` for it. `panos_virtual_wire` is the object the
provider writes at `network/virtual-wire/entry/<name>`, a container this tool has no parse method for. The review
re-measured every provider fact the decision reads, and each one holds (see the provider reads below).

## Review outcome

- The gate is green, and every number the pass recorded reproduces: 58 test modules, 2,049 collected pins,
  2,045 passed, 4 skipped, `110 8` container rows, 50/50/50/1/4 mapping tables, 88 golden `.tf` files.
- No golden byte, no table field, no print and no fixture element changed. The `src/` edits 14D.2 wrote are
  comment-only: `src/panorama_to_terraform.py` and `src/resource_mapping.py` have the same AST before and after
  once docstrings are blanked. `tests/fixtures/interfaces_ethernet.xml` parses to the same element tree, and the
  only run-output difference against `ae20ba5` is the two `SOURCE.txt` lines that name the fixture's own bytes
  (size 2683 to 2725, and the sha256 with it). 14D.2's claim is correct, including the numbers in the
  `acceptance.md` correction.
- The two new pins hold what they say. `test_the_virtual_wire_unit_prints_the_parent_interface_type` fails when
  the decision is reversed in a scratch copy: patching the emitter to print the unit as `panos_virtual_wire`
  makes it fail, and with `panos_virtual_wire` also added to `EMITTED_TYPES` it fails on the block set itself.
  `test_the_pinned_schema_names_no_type_for_a_virtual_wire_unit` reads the pinned schema through the conftest
  fixtures and states no tool behaviour, so it cannot fail on a reversed decision; it is the evidence pin, and it
  fails when the provider changes. Both are kept.
- Three wordings were wrong and are fixed by the two review commits: `docs/COVERAGE_MATRIX.md` §Testing
  methodology named one unit path for both unit types; `acceptance.md` reading 3 named a pango package the pinned
  provider does not import; `backlog.md` credited one pin with name facts it does not measure. The recorded gate
  durations are also restated below, because the pair `497.95 s in the pytest report` and `8 m 48 s of wall time`
  did not reproduce on either run.
- Nothing in the tree, in `src/`, in a fixture, or in any document calls the emit choice open. The criterion 3
  command names 7 lines at `ae20ba5` and 0 lines here.

## Gate measurement on this tree (2026-12-10, single-threaded)

| Command | Answer |
|---|---|
| `/tmp/opencode/ruff17venv/bin/ruff check .` (ruff 0.17.6, the version `requirements.txt` pins; `ruff` on `PATH` is 0.16.10) | `All checks passed!` |
| `/tmp/opencode/ruff17venv/bin/ruff format --check .` | `120 files already formatted` |
| `python3 tools/check_documents.py` | `Every document agrees with measurement.` |
| `python3 -m pytest -p no:cacheprovider` | `2045 passed, 4 skipped in 412.32s (0:06:52)`, exit 0, `time` reports 7 m 22.1 s. An earlier run of the same command on the same tree printed `2045 passed, 4 skipped in 459.23s (0:07:39)` with `time` 8 m 17.6 s. |
| `python3 -m pytest --collect-only -q -p no:cacheprovider`, per-module counts summed | 58 modules, 2,049 pins |
| same collect-only on a copy of `ae20ba5` | 2,047 pins; the full suite there printed `2043 passed, 4 skipped in 403.03s (0:06:43)`, `time` 7 m 22.6 s |
| `which tflint` | nothing; the 4 skips are the four `pytest.skip("tflint binary not found ...")` sites in `tests/test_sanity_gate.py`, at lines 722, 816, 914 and 983 |
| `git diff --stat ae20ba5..HEAD -- tests/golden` | prints nothing |
| `find tests/golden -name '*.tf' \| wc -l` | `88` |

The suite was measured again after the review commits: `python3 -m pytest -p no:cacheprovider --collect-only -q`
sums to 58 modules and 2,049 pins on the tree as it now stands, and `python3 -m pytest -p no:cacheprovider
tests/test_interfaces.py tests/test_coverage_matrix.py tests/test_resource_mapping.py tests/test_golden_files.py`
prints `412 passed in 17.09s`. The full command run once more on the branch tip prints `2045 passed, 4 skipped in
404.26s (0:06:44)`, exit 0, `time` 7 m 19.2 s. The review commits change no file a pin reads. `git diff --stat
ae20ba5..HEAD` names 10 files, 675 insertions and 208 deletions: six markdown (`acceptance.md`, `agent-status.md`,
`backlog.md`, `docs/COVERAGE_MATRIX.md`, `docs/RESOURCE_MAPPING.md`, `to-do.md`), the fixture header comment in
`tests/fixtures/interfaces_ethernet.xml`, and the three Python files, where `src/panorama_to_terraform.py` and
`src/resource_mapping.py` hold only comments and `tests/test_interfaces.py` holds the two new pins and the module
docstring.

## The run on the fixture, measured after the review

- `python3 src/panorama_to_terraform.py tests/fixtures/interfaces_ethernet.xml --output-dir
  /tmp/opencode/review-after` exits 0: `Sanity gate: PASS (0 FAIL, 2 WARN) - 5 .tf files, 2 data files, 7
  resources`, `Property entries inside config-object entries: 20 (property scan: 0 entries with a property no
  output read)`, the unit line `line 57 devices/entry/vsys/entry/network/interface/virtual-wire/units/ethernet1/4.1
  nested-block nested block; parent type from INTERFACE_RESOURCE_TYPES captured: comment, mode, tag, type  [vsys1]`,
  `virtual_wire = {}` for `ethernet1/3` and `ethernet1/4.1`, `tap = {}` for `ethernet1/5`, and
  `comment = "Wire unit on ethernet1/4"` for the unit. `grep -rl "panos_virtual_wire"` over the output names no
  file.
- The two round-trip WARN are `4 entries against 5 blocks` for `panos_ethernet_interface` and `0 entries against
  2 blocks` for `panos_ethernet_layer3_subinterface`. The `CORPUS_GAPS` table in `tests/test_round_trip.py` holds
  19 facts on 8 fixtures, split 3 + 15 + 1.
- Before-and-after: the same run from a copy of `ae20ba5` on that copy's fixture, compared with `diff -r`, prints
  only `size: 2683` / `size: 2725` and the two sha256 lines in `SOURCE.txt`. The pass's own record directories
  `/tmp/opencode/vwprobe-before` and `/tmp/opencode/vwprobe-after` match these two runs byte for byte. No golden,
  pin or document holds the fixture's size or sha256; only the `acceptance.md` correction names those two numbers.
- 14D.2 alone: a copy of `fed33e5` produces output byte-identical to the current tree's output, and its fixture
  comment is what moves the two `SOURCE.txt` lines.
- `python3 -m pytest -p no:cacheprovider tests/test_interfaces.py tests/test_parse_network.py
  tests/test_property_coverage.py tests/test_round_trip.py tests/test_coverage_matrix.py` prints `367 passed` here
  and `365 passed` on the `fed33e5` copy, so the two pins are the whole movement.

## Provider reads, measured again 2026-12-10

`terraform` v1.16.2 at `/usr/bin/terraform`; `terraform init -backend=false -input=false` then
`terraform providers schema -json` in `/tmp/opencode/review-schema`, provider `PaloAltoNetworks/panos ~> 2.0.15`,
lock file resolved to `2.0.15`:

- 128 resource schemas and 128 data-source schemas. `panos_virtual_wire` declares exactly `name` (required),
  `location` (required), `interface1`, `interface2`, `tag_allowed`, `link_state_pass_through { enable }` and
  `multicast_firewalling { enable }`. It declares no `tag`, no `comment`, no `parent` and no `ip`.
- Its `location` has the sub-blocks `ngfw`, `shared`, `template` and `template_stack`, and none of them names
  `vsys`.
- `panos_ethernet_interface` declares the nested attributes `virtual_wire` (`lacp`, `lldp`, `netflow_profile`)
  and `tap` (`netflow_profile`), and declares no `tag` and no `parent`.
- Resource names holding `wire`: `panos_virtual_wire` only, and the same for data sources. Names holding `tap`:
  none. Names holding `subinterface`: `panos_aggregate_layer3_subinterface`, `panos_ethernet_layer3_subinterface`.
- Provider checkout `/home/ryan/external/terraform-provider-panos` at `v2.0.15-1-g1151333`, `go.mod` line 6 names
  `github.com/PaloAltoNetworks/pango v0.10.3-0.20261019143115-98917c80781c`; the same imports are read at the tag
  `v2.0.15`. `internal/provider/virtual_wire.go` uses `sdkmanager.EntryObjectManager` over `virtualwire.Entry`,
  and the re-downloaded pango module states `suffix = []string{"network", "virtual-wire", "$name"}` at
  `network/virtualwire/entry.go:18`, with `Entry` holding `Name`, `Interface1`, `Interface2`,
  `LinkStatePassThrough`, `MulticastFirewalling`, `TagAllowed`.
- `grep -rn "virtual-wire/units"` names nothing in the provider checkout and nothing in the pango module.
  `network/interface/ethernet/entry.go:1349` `tapXml` reads `netflow-profile` and `:1354` `virtualWireXml` reads
  `lacp`, `lldp`, `netflow-profile`.
- The unit packages the provider imports are `network/interface/ethernet/subinterface/layer3` (`entry.go:18`,
  `network/interface/ethernet/$parent/layer3/units/$name`) and `network/interface/aggregate/subinterface/layer3`
  (`entry.go:18`, `network/interface/aggregate-ethernet/$parent/layer3/units/$name`).
  `network/subinterface/ethernet/layer3/entry.go:18` states the ethernet suffix too, and no provider file imports
  it; that is what `ea560c1` corrects.
- The PAN-OS 11.2 page for Network > Virtual Wires states the five settings (name, two Ethernet interfaces, Tag
  Allowed 0-4094 or a range, Multicast Firewalling, Link State Pass Through) and that a virtual wire
  subinterface must use a tag absent from the parent's Tag Allowed list. `panos/network.py` states `VirtualWire`
  at line 743 and writes its `tag` to the path `tag-allowed` at line 773.

## What the tool does today with a virtual wires entry

`/tmp/opencode/review-vwexport/virtual_wires_export.xml` models one `network/virtual-wire/entry` named
`vw-office` (`interface1`, `interface2`, `tag-allowed`, `comment`, `multicast-firewalling/enable`,
`link-state-pass-through/enable`), two ethernet entries with `<mode>virtual-wire</mode>`, one layer-3 ethernet
entry, and one virtual-wire unit. `python3 src/panorama_to_terraform.py` on it exits 0:

- `4 interfaces` are found; the wire entry joins none of them.
- The console prints `Entry Coverage: 1 container(s) the parser does not read` and the line
  `line 50  devices/entry/vsys/entry/network/virtual-wire  no parse method reads this container (1 entry)`.
- `CONVERSION_REPORT.txt` gives the entry the destination `unaccounted`:
  `line 51  devices/entry/vsys/entry/network/virtual-wire/vw-office unaccounted  no parse method reads
  devices/entry/vsys/entry/network/virtual-wire  captured: name only  [vsys1]`, in both the gap list and the
  entry list. The counts read `emitted 3, nested-block 1, bookkeeping 1, skipped 1, unaccounted 1`.
- `MANUAL_SETUP_REPORT.txt` has the container under `Entry Coverage: Containers The Parser Does Not Read` with
  `1 entry - no parse method reads this container`, and no other section names the entry.
- The sanity gate does not report it: `Sanity gate: PASS (0 FAIL, 2 WARN)`, and the two WARN are the round-trip
  counts `3 against 4` for `panos_ethernet_interface` and `0 against 1` for `panos_ethernet_layer3_subinterface`.
  No check in `src/sanity_checks.py` reads the container coverage, so an `unaccounted` entry cannot fail the gate.
- `Property entries inside config-object entries: 14 (property scan: 0 entries with a property no output read)` —
  the entry is outside the scan scope, because `matrix_row_for` answers no row for its container, so no
  property-scan finding and no round-trip finding names `vw-office`. No `.tf` file, data file or import row names
  it, and the words `tag_allowed`, `interface1` and `multicast` appear nowhere in the output.

So the entry is reported, not silent, but it reaches no output an operator can apply, and nothing in the gate
counts it. That is the fact a next piece builds on.

## Open for the next task

- The follow-up, drafted in this review as **14E** in the `to-do.md` Epic 14 section and named in `backlog.md`:
  a fixture that states `network/virtual-wire/entry` with `interface1`, `interface2`, `tag-allowed`,
  `link-state-pass-through` and `multicast-firewalling`, then the container row, the parse method, `EMITTED_TYPES`,
  `LOCATION_SCHEMA` and `COVERAGE_MATRIX` rows, the writer, the goldens and the pins. The scratch export above is a
  measured starting shape; it is not in the repository. The criteria are not written yet, so 14E is a draft entry,
  not a piece in progress.
- The unit tag value and the unit nesting still reach no printed line (`backlog.md`). The pin named there holds
  the `wire` name facts only; the `tap` name scan is measured in `acceptance.md` and pinned nowhere.
- The level a live Panorama export writes for a virtual-wire unit is still a live-target fact (`backlog.md`).
- `14B.2` stays blocked on the F3.5 rulebase value, and decision 7 of `docs/IMPORT_BINDING.md` §2 stays untaken.
