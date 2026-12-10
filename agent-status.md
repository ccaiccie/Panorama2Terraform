# Agent Status

## Current position (the `virtual-wire-emit` worktree, Epic 14 piece 14D, planning done, 2026-12-09)

The worktree `virtual-wire-emit` is branched from main at `ae20ba5`. The main checkout at
`/home/ryan/external/Panorama2Terraform` is untouched, and nothing here is merged.

The planning phase is done. The task is 14D in `to-do.md`: whether the run emits `panos_virtual_wire` for a
virtual-wire unit. The choice is taken and is in `acceptance.md`, together with the readings it rests on, the
pieces 14D.1 to 14D.5, and the criteria each piece must satisfy. The short answer: the run keeps the
`nested-block` print and emits no `panos_virtual_wire`, so no print, container row, golden byte or corpus gap
count moves.

Baseline gate on this tree, measured 2026-12-09 before any change: `ruff check .` reports no finding, `ruff format
--check .` reports no finding on 120 files (ruff 0.17.6, read from a temporary environment at
`/tmp/opencode/ruff17venv` because `requirements.txt` pins that version and the machine holds 0.16.10), `python3
tools/check_documents.py` reports no finding, and `python3 -m pytest -p no:cacheprovider` passes over 58 test
modules and 2,047 collected pins, 2,043 passed and 4 skipped, in 7 m 35 s. Terraform here is 1.16.2 at
`/usr/bin/terraform`, `tflint` is absent, and `terraform init` against the pinned provider succeeds offline.

Readings taken 2026-12-09, held here so the implementation phase does not re-read them:

- `terraform providers schema -json` against `PaloAltoNetworks/panos ~> 2.0.15` (128 resources, 128 data sources):
  `panos_virtual_wire` states `name`, `location`, `interface1`, `interface2`, `link_state_pass_through { enable }`,
  `multicast_firewalling { enable }` and `tag_allowed`, and states no `comment`, `tag`, `parent` or `ip`; its
  `location` names `ngfw`, `shared`, `template` and `template_stack`, and none of them carries `vsys`. No resource
  name holds `tap`, and the only unit types are `panos_ethernet_layer3_subinterface` and
  `panos_aggregate_layer3_subinterface`. `panos_ethernet_interface` states the nested attributes `virtual_wire`
  (`lacp`, `lldp`, `netflow_profile`) and `tap` (`netflow_profile`). Schema held at
  `/tmp/opencode/schemaprobe/schema.json`.
- The provider checkout at `/home/ryan/external/terraform-provider-panos` (`v2.0.15-1-g1151333`) and the pango
  module its `go.mod` names, read from `/tmp/opencode/pango`: the virtual-wire type is written at
  `network/virtual-wire/entry/<name>`, the ethernet entry reads `<virtual-wire>` and `<tap>` as blocks inside the
  entry, and the module holds one subinterface package, `network/subinterface/ethernet/layer3`.
- Three PAN-OS 11.2 pages: the virtual wires settings, the virtual wire interface settings, and the virtual wire
  subinterface settings. The URLs are in `acceptance.md`.
- A run on `tests/fixtures/interfaces_ethernet.xml` into `/tmp/opencode/vwprobe`: 5 `.tf` files, 2 data files, 7
  resources, gate PASS with 0 FAIL and 2 WARN, the container entry
  `network/interface/virtual-wire/units/entry name="ethernet1/4.1"` printed as a `panos_ethernet_interface` with
  `comment` and `virtual_wire = {}`, and no file names `panos_virtual_wire`.

Phases left: implementation of 14D.1 to 14D.5, then review, repeating implementation and review until the review
passes; the merge back to main is part of the review.
