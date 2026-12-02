# Acceptance criteria — recording pass for the planning questions

Current task: record the decisions the owner confirmed on 2026-12-02 (six recorded
decisions plus the boundary choice for one fact), then write the first piece the
recorded decisions unblock, piece 14C.3 on the permanence of `imports.tf`.

This file states only the criteria for this task and holds no rule, per
`docs/WRITING_RULES.md` rule 3.

## Criteria for the recording pass

1. Each recorded decision is stated once at its owner document:
   - the permanence of `imports.tf` at `docs/IMPORT_BINDING.md` decision 9;
   - the read-through order at `docs/IMPORT_BINDING.md` decision 8, in the narrow form
     the owner accepted (no name carries both shapes, the emitted set wins);
   - the pattern measurement at its owner line in `backlog.md`, closed as accepted with
   no pin;
   - the mocking record's epic number at `docs/API_DOCUMENTATION_AND_MOCKS.md` §5, which
   becomes Epic 17, and at the `PLAN.md` epic entry;
   - the lint pin answer at `docs/GATE_AND_CI.md`, naming the binary that answered it.
2. Fact 10 stays open and holds the offline measurement, naming Terraform 1.16.2, with no
   pin, because the owner chose the measurement-at-the-owner boundary and no external-command
   check is added. The condition "no pin can read it, because a plan needs a device" is
   replaced by the reason the owner chose, so the file no longer states a false condition.
3. The stale virtual-wire claim is corrected at the four places that state it, and the
   documents that state it become accurate without moving any row or any golden.
4. `tools/check_documents.py` reports no finding, including its rule that a fact carries a
   provenance word, and the writing-rule set still has exactly one owner.
5. `ruff` reports no finding on the tree with the pinned version, and the pin move and the
   one finding are recorded in the same commit.
6. No test calls a network, no test calls a binary, no pin holds a live fact, and no pin
   reads `tools/`.
7. The tracked markdown set matches the recorded decisions: `PLAN.md` shows Epic 17 with its
   pieces and no closed Epic 14 phase remains; `to-do.md` holds the open pieces with the
   blocked condition named; `backlog.md` holds the live facts and the closed process-debt
   entries; `agent-status.md` states the position and the offline conditions.
8. `pytest` passes on the tree with the pinned versions.
9. The commit is a single commit in the conventional-commits style, and the root holds no
   measurement file: the Terraform measurement workspace stays outside the repository.

## Criteria for piece 14C.3, written after the recording pass

1. `docs/IMPORT_BINDING.md` §6 states the permanence rule for generated content, and the
   generated `README.md` template states the wording the run writes for an import block that
   has already applied.
2. The report rule stays unchanged, and the rule at `docs/REPORTING_AND_ROUNDS.md` that a run
   names the units it built is not moved or restated.
3. A pin holds the wording at the generated template, in the same shape as the pins that read
   the other generated templates.
4. `tools/check_documents.py` reports no finding, `ruff` reports no finding, and `pytest`
   passes on the tree with the pinned versions.
