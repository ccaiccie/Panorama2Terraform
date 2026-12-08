# Watched rules

This document is the index of the shape-table rules and the write-path rules. Each entry names one rule in the
shortest wording that identifies it, links to the owner that already states it, and names the pin that holds it
where a pin exists. The document states no rule of its own and restates no row, so it is the links
(`docs/WRITING_RULES.md` rules 1, 3 and 5). It states no test count (`docs/WRITING_RULES.md` rule 2).

`docs/README.md` names it, and `README.md` names it too. The pin that holds this document's place in the index is
`tests/test_layout.py::test_the_indexes_name_every_document_under_them`. `agent-status.md` keeps the status, the
links and the recorded measurements, and states no rule.

Three rules are test-set facts: the fixture-assembler rule, the corpus-scan rule, and the cycle-fixture rule. Each
has no `src/` module owner, so the test module that states it is named as its owner. Rule wording that no owner
states is recorded in `backlog.md` as an open finding, and §23 names the owner that should state it.

## 1. The shape table

Owner: `src/input_shapes.py` (`SHAPE_TABLE`), stated in `docs/INPUT_SHAPES.md` §3.

| Rule | Owner | Pin |
|---|---|---|
| One owner module, one row shape | `docs/INPUT_SHAPES.md` §3 | `tests/test_input_shapes.py::test_the_table_is_data_with_one_row_shape` |
| No document restates a row | `docs/WRITING_RULES.md` rule 1, read by check 7 | no pin: a wording check is a document review |
| The pins define no row shape and no row of their own | `docs/INPUT_SHAPES.md` §3 | `tests/test_input_shapes.py::test_the_pins_define_no_row_shape_and_no_row_of_their_own` |
| No test module holds a row line or a print shape of its own | `docs/INPUT_SHAPES.md` §3 | `tests/test_input_shapes.py::test_no_test_module_holds_a_row_line_or_a_print_shape_of_its_own` |
| The module states no rule an owner states | `docs/INPUT_SHAPES.md` §3 | `tests/test_input_shapes.py::test_the_module_states_no_rule_an_owner_states` |
| Each held row is measured through the owner its `measured_through` names | `docs/INPUT_SHAPES.md` §3 | `tests/test_input_shapes.py::test_no_row_is_pending_so_the_pins_measure_every_row_through_an_owner_they_call` |
| A pending row states no line and names no owner, so no pin measures a line for it | `docs/INPUT_SHAPES.md` §3 rules 1 and 3 | `tests/test_input_shapes.py::test_the_table_is_data_with_one_row_shape`, which reads `measured_through` as the empty value a pending row states and holds the two-word vocabulary; no row is pending, so the read answers as an absence |
| A pending row names the decision or the piece it waits for, so a decision cannot hold a row by itself | `docs/INPUT_SHAPES.md` §3 rule 3, which states it | `tests/test_input_shapes.py::test_no_row_is_pending_so_the_pins_measure_every_row_through_an_owner_they_call`, which reads `pending_on` as empty for every row |
| A held refusal row prints the line its owner states | `docs/INPUT_SHAPES.md` §3 | `tests/test_input_shapes.py::test_a_held_refusal_row_prints_the_line_its_owner_states` |
| An accepted row answers no refusal when the shared read rule reads its content | `docs/INPUT_SHAPES.md` §3 | `tests/test_input_shapes.py::test_an_accepted_row_answers_no_refusal_through_the_shared_read_rule` |
| A console-line row holds no prefix, because the prefix is the part its owner states | `src/container_coverage.py` (`CONSOLE_PREFIX`) | `tests/test_input_shapes.py::test_a_held_console_row_prints_the_fact_through_the_block_its_owner_states` |
| The shape is read from the bytes and not from a file name | `docs/INPUT_SHAPES.md` §3 | `tests/test_input_shapes.py::test_the_shape_is_decided_from_the_bytes_and_not_from_a_file_name` |
| No row names a file name, an extension, or a fixture | `docs/INPUT_SHAPES.md` §3 | `tests/test_input_shapes.py::test_no_row_names_a_file_name_or_a_fixture` |
| The size row is measured against the expansion, not the compressed size | `docs/INPUT_SHAPES.md` §3 rule 2 | `tests/test_input_shapes.py::test_the_decompression_row_is_measured_against_the_expansion_and_not_the_compressed_size` |
| The DTD row is measured by the parser, not by a text search | `docs/INPUT_SHAPES.md` §3 rule 2 | `tests/test_input_shapes.py::test_the_dtd_row_is_measured_by_the_parser_and_not_by_a_text_search` |
| The record row is measured through the record build rule | `docs/INPUT_SHAPES.md` §3, `src/provenance.py` | `tests/test_input_shapes.py::test_the_record_row_is_measured_through_the_record_build_rule` |
| The member rule line holds only the origin as a measured part | `docs/INPUT_SHAPES.md` §2 rule 4, `src/input_shapes.py` | `tests/test_input_shapes.py::test_the_member_rule_line_holds_only_the_origin_as_a_measured_part` |
| The table mirrors the member rule and holds no wording of its own | `docs/INPUT_SHAPES.md` §2 rule 4 | `tests/test_input_shapes.py::test_the_table_mirrors_the_member_rule_and_holds_no_wording_of_its_own` |
| The declaration is row data and no pin holds a member of its own | `docs/INPUT_SHAPES.md` §3, `src/input_shapes.py` | `tests/test_input_shapes.py::test_the_declaration_is_row_data_and_no_pin_holds_a_member_of_its_own` |
| Both entry points print the same line for the same bytes | `docs/INPUT_SHAPES.md` §3, `docs/ARCHITECTURE.md` §1.1 | `tests/test_input_shapes.py::test_both_entry_points_print_the_same_line_for_the_same_bytes` |

## 2. The corpus read set (test-set fact)

The corpus-scan rule has no `src/` module owner. `src/input_shapes.py` states the read rule; the set the corpus pins
read is stated in the test module, so the test module is its owner.

| Rule | Owner | Pin |
|---|---|---|
| The fixture names a corpus pin reads, less the fixtures the read rule refuses | `tests/conftest.py::corpus_fixtures`, stated as data with the order the pins read | `tests/test_build_kitchen_sink.py::test_the_read_set_is_the_set_the_corpus_pins_read_less_the_record` |
| The read rule is the input rule read on committed files, so a hostile fixture is skipped by rule and not by name | `docs/ARCHITECTURE.md` §1.1 | `tests/test_build_kitchen_sink.py::test_the_read_rule_is_the_input_rule_read_on_committed_files` |
| The rule answers for a fixture the tool has never seen | `tests/conftest.py::corpus_fixtures` | `tests/test_build_kitchen_sink.py::test_the_read_rule_answers_for_a_fixture_the_tool_has_never_seen` |
| A fixture name is not a rule | `tests/conftest.py::corpus_fixtures` | `tests/test_build_kitchen_sink.py::test_the_committed_shape_pair_is_read_by_rule_and_not_by_name` |
| A committed API response is not corpus material, so it sits in its own set | `docs/ARCHITECTURE.md` §1.1 | `tests/test_build_kitchen_sink.py::test_the_assembler_reads_the_corpus_and_not_the_response_set` |
| The size of the printed fixture set is data in one table, read as data by the pin that holds it, so a fixture that joins or leaves the corpus moves that pin in the same commit | `tests/conftest.py` (`CORPUS_ROWS`), named by `docs/ARCHITECTURE.md` §1.1 | `tests/test_build_kitchen_sink.py::test_the_read_set_is_the_set_the_corpus_pins_read_less_the_record` |

## 3. The tool generators (test-set fact)

Owner: `docs/ARCHITECTURE.md` §1.1, `tools/README.md` §The rule the fixture assembler keeps, and
`tools/README.md` §The rule the response builder keeps. Both generators are test-set facts: no `src/` module owns
them, so the test module that states their rules is their owner.

| Rule | Owner | Pin |
|---|---|---|
| The assembler is a generator, not a pin, so no document or test claims its output is the committed fixture | `docs/ARCHITECTURE.md` §1.1, `tools/README.md` | `tests/test_build_kitchen_sink.py::test_the_tool_is_not_a_pin_on_the_record` |
| The tool writes no file, so a run cannot change the record the goldens read | `tools/README.md` | `tests/test_build_kitchen_sink.py::test_the_tool_writes_no_file_so_the_record_stays_the_record` |
| The tool names no fixture in its source except its own record | `tests/test_build_kitchen_sink.py` | `tests/test_build_kitchen_sink.py::test_the_tool_names_no_fixture_in_its_source` |
| `tools/` is not on the test path, so the module reads the tool through `importlib` on the path `tests/conftest.py` builds once | `docs/ARCHITECTURE.md` §1.1 | no pin: the module body is the harness |
| Two runs on the committed set answer the same bytes | `tools/README.md` | `tests/test_build_kitchen_sink.py::test_two_runs_on_the_committed_set_answer_the_same_bytes` |
| The response builder is a generator, not a pin, so a run cannot grow the committed response set the pins read | `docs/ARCHITECTURE.md` §1.1, `tools/README.md` | `tests/test_build_api_responses.py::test_the_tool_writes_no_file_so_the_response_set_stays_the_set_the_pins_read` |
| The response builder names each response by the key-free identity hash the fetch layer computes for the request it answers, so it cannot name one by an assembled path, and its identity carries no credential | `docs/API_DOCUMENTATION_AND_MOCKS.md` §4 requirement 1, `src/source_fetch.py`, stated as data in `tools/build_api_responses.py` | `tests/test_build_api_responses.py::test_the_identity_name_is_the_key_free_identity_hash_the_record_reads`, `tests/test_build_api_responses.py::test_the_identity_rule_carries_no_credential` |
| The documented envelope shape is data, so the success bytes the builder assembles are bytes the response check accepts and the same content read under its error status value is refused, and the error half fills no name, no code value and no detail value | `docs/API_DOCUMENTATION_AND_MOCKS.md` §2, `src/source_fetch.py` | `tests/test_build_api_responses.py::test_the_envelope_data_agrees_with_the_response_check_through_the_door` |
| Content read from a corpus fixture survives the envelope, so the tree the door holds for the response is the fixture's tree | `docs/API_DOCUMENTATION_AND_MOCKS.md` §4 requirement 3, `tools/README.md` | `tests/test_build_api_responses.py::test_the_content_survives_the_envelope_for_every_accepted_fixture` |
| The builder's read rule is the input rule read on committed files, so a hostile fixture is skipped by rule and not by name | `docs/ARCHITECTURE.md` §1.1, `tools/README.md` | `tests/test_build_api_responses.py::test_the_read_rule_is_the_input_rule_read_on_committed_files` |
| The builder reads the corpus and never the committed response set | `docs/ARCHITECTURE.md` §1.1 | `tests/test_build_api_responses.py::test_the_tool_reads_the_corpus_and_not_the_response_set` |
| The run states what its read rule decided, so each block it prints names the request identity, the entry name, the fixture the content came from, and the doc-derived label | `tools/README.md` | `tests/test_build_api_responses.py::test_the_run_prints_one_block_per_accepted_fixture_and_one_line_per_fixture_it_skipped` |

## 4. The identity key

Owner: `docs/ARCHITECTURE.md` §5, read through `src/state_coverage.py` (`ownership_key`).

| Rule | Owner | Pin |
|---|---|---|
| One identity key rule, so the shadow scan, the ownership order and the state scan read their keys through it | `docs/ARCHITECTURE.md` §5, `src/state_coverage.py` | `tests/test_state_coverage.py::test_the_identity_keys_are_not_properties`, `tests/test_shadow_coverage.py::test_the_matrix_row_is_the_key_not_the_name_alone` |
| No module states a second key or a second digest rule | `docs/ARCHITECTURE.md` §5, `src/unit_manifest.py` (`identity_digest`) | `tests/test_state_coverage.py::test_the_serial_fact_names_no_second_identity_key_and_no_new_fact_key`, `tests/test_unit_manifest.py::test_the_directory_name_is_the_sanitized_name_plus_the_digest` |
| The key names the parent scope for a shadow | `src/shadow_coverage.py`, `docs/ARCHITECTURE.md` §3.2 | `tests/test_shadow_coverage.py::test_the_key_names_the_parent_scope` |
| One key is one parent entry, so one finding names one parent entry | `src/shadow_coverage.py`, `docs/ARCHITECTURE.md` §3.2 | `tests/test_shadow_coverage.py::test_one_child_entry_against_two_parent_entries_is_two_findings` |
| The report line names which parent entry the child repeats, and the parent entry stays in the report | `docs/ARCHITECTURE.md` §3.2 | `tests/test_shadow_coverage.py::test_the_report_line_names_which_parent_entry_the_child_repeats` |
| Both sources are read with the same row rule | `docs/ARCHITECTURE.md` §1, `src/shadow_coverage.py` | `tests/test_shadow_coverage.py::test_the_parent_is_read_with_the_same_row_rule` |

## 5. The console line

Owner: `docs/ARCHITECTURE.md` §3.2, read through `src/container_coverage.py` (`console_line`). Check 4 reads the
shape string once in that section, so the section keeps the shape and every scan calls it. Check 4 also reads the
section for `PRINTING_KINDS`, so the section names the table that owns the pairing and holds no list of the kinds.

| Rule | Owner | Pin |
|---|---|---|
| The shape is stated in one place, so a scan states its fact phrase and its block header and calls it | `docs/ARCHITECTURE.md` §3.2 | `tests/test_container_coverage.py::test_the_console_line_shape_is_stated_in_one_place` |
| A finding kind that prints must fit the four parts: one position, one identity, one fact | `src/container_coverage.py` | `tests/test_property_coverage.py::test_the_console_fact_names_the_parsed_object_key_and_not_the_xml_tag`, `tests/test_shadow_coverage.py::test_the_shadow_line_shape_is_fixed`, `tests/test_state_coverage.py::test_the_ownership_line_shape_is_fixed`, `tests/test_state_coverage.py::test_the_drift_line_shape_is_fixed`, `tests/test_reference_edges.py::test_the_cycle_line_shape_is_fixed` |
| A source named on a console line is the source name, never the path | `docs/ARCHITECTURE.md` §3.2 rule 6 | `tests/test_container_coverage.py::test_report_names_the_source_not_the_path`, `tests/test_entry_coverage.py::test_report_names_the_source_not_the_path`, `tests/test_entry_coverage.py::test_the_entry_line_prints_no_source` |
| A fact that compares two entries or two units prints in the report only | `docs/ARCHITECTURE.md` §3.2, `docs/IMPORT_BINDING.md` §2 decision 4 | `tests/test_property_coverage.py::test_the_pair_answer_prints_in_the_report_only_and_moves_no_console_kind`, `tests/test_round_trip.py::test_the_rule_prints_no_scan_line`, `tests/test_state_coverage.py::test_the_console_prints_no_state_line_and_the_exit_code_is_unchanged`, `tests/test_reference_edges.py::test_a_cycle_does_not_change_the_exit_code_and_the_console_prints_no_line`, `tests/test_sanity_gate.py::test_the_join_prints_no_console_line_and_stays_a_warn` |
| The table `PRINTING_KINDS` is the one statement of the kinds that print and the module that prints each, so the pin holds it against the call sites in both directions and holds no list of its own | `src/container_coverage.py` (`PRINTING_KINDS`), named by `docs/ARCHITECTURE.md` §3.2 | `tests/test_container_coverage.py::test_the_console_line_shape_is_stated_in_one_place` |
| Each kind the table states prints through the shape | `src/container_coverage.py` (`PRINTING_KINDS`) | `tests/test_container_coverage.py::test_console_lists_the_findings`, `tests/test_entry_coverage.py::test_console_reports_the_gaps_and_prints_nothing_extra`, `tests/test_property_coverage.py::test_the_console_prints_the_property_findings`, `tests/test_shadow_coverage.py::test_the_console_prints_the_shadow_line_and_the_exit_code_is_unchanged`, `tests/test_split_device_groups.py::test_the_splitter_prints_the_fact_it_read_for_a_file_with_no_device_group_row` |
| The console prints nothing for a run with no finding of that kind | `docs/ARCHITECTURE.md` §3.2 | `tests/test_property_coverage.py::test_the_console_prints_no_property_block_for_a_run_with_no_finding`, `tests/test_shadow_coverage.py::test_the_console_prints_no_shadow_block_for_a_run_with_no_parent` |

## 6. The report line and the captured part

Owner: `src/entry_coverage.py` (`captured_part`, `PRINTS_VALUE_KINDS`, `NAMES_NO_FIELD_KINDS`), stated in
`docs/ARCHITECTURE.md` §3.1 and §3.2, with the honesty rules in `docs/COVERAGE_MATRIX.md` §Row schema.

| Rule | Owner | Pin |
|---|---|---|
| One entry is one report row, at section level only | `docs/ARCHITECTURE.md` §3.2 rule 1 | `tests/test_container_coverage.py::test_property_level_entries_are_not_findings`, `tests/test_entry_coverage.py::test_property_entries_are_counted_on_the_parent_row`, `tests/test_entry_coverage.py::test_predefined_entries_are_not_rows` |
| Object type is the `section_path` of the entry's container, with no second naming rule | `docs/ARCHITECTURE.md` §3.2 rule 2, `docs/ARCHITECTURE.md` §5 | `tests/test_entry_coverage.py::test_object_type_is_the_f4_2_section_path` |
| The captured part is stated in one place, so `entry_line` and `gap_fact` print the same words for the same finding | `src/entry_coverage.py` (`captured_part`) | `tests/test_property_coverage.py::test_the_report_line_reads_the_region_addresses_it_prints`, `tests/test_entry_coverage.py::test_report_line_fields_are_in_report_order` |
| `PRINTS_VALUE_KINDS` must stay data: no writer branch decides the shape per kind | `src/entry_coverage.py`, stated as data with the matching data set | no pin: the pins read the two sets as data |
| A `bookkeeping` row states the row identity only, because its fact is a relation the entry carries no value for | `src/entry_coverage.py` (`NAMES_NO_FIELD_KINDS`), `docs/COVERAGE_MATRIX.md` §Row schema | `tests/test_property_coverage.py::test_the_bookkeeping_line_names_no_field_for_the_membership_entry_it_marks`, `tests/test_round_trip.py::test_a_bookkeeping_row_is_not_counted` |
| A `nested-block` row names only the fields the read record holds, because the print is the only output its entry reaches | `docs/COVERAGE_MATRIX.md` §Row schema | `tests/test_property_coverage.py::test_the_nested_block_line_names_only_the_fields_the_emitter_reads` |
| A kind that names field names names only fields a read reaches | `docs/COVERAGE_MATRIX.md` §Row schema | `tests/test_coverage_matrix.py::test_declared_property_is_a_key_the_emitter_reads` |
| A row that prints a value carries the captured object through `row_for`, because `fields` holds the names only | `src/entry_coverage.py` | `tests/test_entry_coverage.py::test_mark_records_the_entry_and_returns_the_recorded_object`, `tests/test_entry_coverage.py::test_fields_added_through_the_recorded_object_are_recorded`, `tests/test_property_coverage.py::test_read_record_tracks_the_keys_an_output_reads` |
| The value shape is `report_value` at the report line and `sanity_checks.value_shape` at the gate | `src/entry_coverage.py`, `src/sanity_checks.py`, `docs/ARCHITECTURE.md` §1 | `tests/test_protocol_object.py::test_value_shape_is_the_reader_inverse_for_every_shape_word` |
| A rule that prints a value is a rule about a read, so the pin that holds it runs the pipeline in process | `tests/conftest.py` (test-set fact), `docs/API_CONVERSION_PATH.md` §5 | `tests/test_property_coverage.py::test_measured_reads_equal_the_declared_properties`, `tests/test_round_trip.py::test_the_entry_count_is_read_through_the_ledger_and_the_scan_scope_rule` |

## 7. The destination one entry takes

Owner: `docs/ARCHITECTURE.md` §3.2, read through `src/entry_coverage.py` (`EntryLedger.destination`).

| Rule | Owner | Pin |
|---|---|---|
| One place answers a destination, in the order: the per-entry fact on the recorded object, the `mark` recorded, the container table row | `docs/ARCHITECTURE.md` §3.2, `src/entry_coverage.py` | `tests/test_entry_coverage.py::test_the_destination_is_read_from_the_recorded_object_after_the_mark`, `tests/test_entry_coverage.py::test_scope_entry_destination_comes_from_the_table_row` |
| `mark` states no destination of its own, so a call site that states one for a report-only entry restates a fact the entry already holds | `src/entry_coverage.py`, `docs/ARCHITECTURE.md` §1 | `tests/test_entry_coverage.py::test_report_only_entry_destination_is_report` |
| The fact is read through `RecordingDict.value()`, so the decision records no property use and the order of `mark` and the field cannot change the answer | `docs/ARCHITECTURE.md` §3.2, `src/entry_coverage.py` | `tests/test_property_coverage.py::test_parse_time_read_is_not_a_property_use`, `tests/test_state_coverage.py::test_the_state_scan_read_does_not_count_as_a_property_read` |
| `mark_skipped` records no object, so a skipped entry answers through the mark | `docs/ARCHITECTURE.md` §3.2, `src/entry_coverage.py` | `tests/test_entry_coverage.py::test_mark_skipped_records_the_reason`, `tests/test_entry_coverage.py::test_skipped_entry_destination_beats_the_table_row` |
| The cross-check counts only `emitted` rows, so an entry the run reports enters no count | `docs/ARCHITECTURE.md` §4.6, `docs/COVERAGE_MATRIX.md` §Row schema | `tests/test_round_trip.py::test_an_entry_the_run_reports_is_not_counted`, `tests/test_round_trip.py::test_a_kind_that_writes_no_block_is_not_counted`, `tests/test_round_trip.py::test_a_row_no_entry_measures_is_not_a_count_row` |

## 8. The two file sets and the write path

Owner: `docs/CODEBASE_ASSEMBLY.md` §14, read through `src/write_path.py`.

| Rule | Owner | Pin |
|---|---|---|
| The two sets are distinct, and a new file shape must name which set it belongs to | `docs/CODEBASE_ASSEMBLY.md` §14 | `tests/test_write_path.py::test_the_unit_set_and_the_codebase_root_set_are_distinct`, `tests/test_write_path.py::test_a_new_unit_set_file_shape_names_the_unit_set_and_the_two_counts_do_not_move` |
| The run writes one directory per unit the manifest names | `docs/CODEBASE_ASSEMBLY.md` §14 | `tests/test_write_path.py::test_the_run_writes_one_directory_per_unit_the_manifest_names` |
| A per-unit file names no path, so the reader names the unit | `docs/CODEBASE_ASSEMBLY.md` §14 | `tests/test_write_path.py::test_a_per_unit_file_names_no_path_so_the_reader_names_the_unit` |
| The report counts, the console line, and the tests that read the file set change with a new file shape | `docs/CODEBASE_ASSEMBLY.md` §14, `docs/ARCHITECTURE.md` §3.2 | `tests/test_sanity_gate.py::test_the_report_counts_both_file_sets`, `tests/test_data_file_gate.py::test_the_report_names_both_file_sets`, `tests/test_write_path.py::test_the_golden_set_reads_as_the_unit_set_so_the_case_holds_unit_directories` |
| No rule reads a file outside the two sets | `docs/CODEBASE_ASSEMBLY.md` §14 | `tests/test_write_path.py::test_no_rule_reads_a_file_outside_the_two_sets` |

## 9. The write boundary

Owner: `docs/MULTI_RUN_CODEBASE.md` §6, stated in `src/write_path.py`.

| Rule | Owner | Pin |
|---|---|---|
| The run overwrites the file shapes it has content for inside the unit directory its own set names | `docs/MULTI_RUN_CODEBASE.md` §6 | `tests/test_write_path.py::test_the_run_overwrites_the_files_it_owns_in_a_unit_directory_it_wrote_into` |
| The run removes no file and no directory | `docs/MULTI_RUN_CODEBASE.md` §6 | `tests/test_write_path.py::test_the_run_deletes_no_file_in_the_codebase_it_wrote_into`, `tests/test_write_path.py::test_the_write_path_states_no_delete_rule_and_the_only_file_removal_is_the_cache_prune` |
| The run owns only the files in the two sets, so an operator file at the codebase root is left as the operator wrote it | `docs/MULTI_RUN_CODEBASE.md` §6, `docs/CODEBASE_ASSEMBLY.md` §11 | `tests/test_write_path.py::test_the_run_writes_no_file_it_does_not_own` |
| The run holds no record of what it wrote, so the difference between two runs is read through git | `docs/MULTI_RUN_CODEBASE.md` §6 | `tests/test_write_path.py::test_the_write_path_holds_no_record_of_what_it_wrote` |
| A write-boundary pin reads a solo run of the same fixture as the shape set, because a byte that agrees with an earlier run is not marked | `backlog.md`, the measured reason | `tests/test_write_path.py::test_the_run_overwrites_the_files_it_owns_in_a_unit_directory_it_wrote_into` |
| The only file-removal call in `src/` is `provenance.prune`, which acts on cache entries outside the two sets, so a delete rule anywhere in `src/` would need a new pin | `src/provenance.py`, `docs/ARCHITECTURE.md` §3.3 | `tests/test_write_path.py::test_the_write_path_states_no_delete_rule_and_the_only_file_removal_is_the_cache_prune` |

## 10. The two unit sets

Owner: `docs/MULTI_RUN_CODEBASE.md` §5, read through `src/unit_manifest.py` (`units`) and
`src/sanity_checks.py` (`unit_directories`).

| Rule | Owner | Pin |
|---|---|---|
| A rule that names a unit for a directory, an owner, or an edge reads the run's set through the one function | `docs/MULTI_RUN_CODEBASE.md` §5 | `tests/test_unit_manifest.py::test_the_join_reads_the_unit_set_through_this_rule`, `tests/test_unit_manifest.py::test_the_units_the_run_names_are_the_units_it_wrote_files_inside`, `tests/test_round_trip.py::test_the_unit_is_read_through_the_one_unit_rule` |
| A unit exists only when the ledger has a row in it | `docs/MULTI_RUN_CODEBASE.md` §2 rule 5, `src/unit_manifest.py` | `tests/test_unit_manifest.py::test_one_row_per_combination_of_the_five_facts` |
| A gate rule that names the unit a finding sits in reads the codebase set, and a rule that compares two sets reads the run's set, so a unit the run read no rows for enters no count | `docs/MULTI_RUN_CODEBASE.md` §5, `docs/CODEBASE_ASSEMBLY.md` §14 | `tests/test_sanity_gate.py::test_for_a_single_run_the_run_set_and_the_record_set_are_the_same_set`, `tests/test_unit_manifest.py::test_the_two_unit_sets_differ_only_by_the_units_read_through_the_record`, `tests/test_data_file_gate.py::test_the_data_rule_reads_a_merged_record_through_the_same_reader` |
| A call that passes no ledger names no run, so `sanity_checks.unit_directories` reads the record, and the block rules, the data rule and the report counts read the codebase set | `docs/MULTI_RUN_CODEBASE.md` §5, `docs/ARCHITECTURE.md` §4.6 | `tests/test_sanity_gate.py::test_the_rule_reports_not_run_when_the_gate_has_no_index`, `tests/test_round_trip.py::test_the_rule_reports_not_run_when_the_caller_passes_no_ledger`, `tests/test_sanity_gate.py::test_the_block_rules_read_the_whole_codebase_for_a_partial_run` |
| No gate rule states a unit rule of its own, and no rule reads the run's set as the codebase set | `docs/MULTI_RUN_CODEBASE.md` §5 | `tests/test_unit_manifest.py::test_the_codebase_unit_set_is_read_through_the_one_unit_rule`, `tests/test_unit_manifest.py::test_the_gate_reads_the_manifest_through_unit_manifest` |
| The fact order is the identity join, so a new fact changes every digest and every golden in the same commit | `docs/CODEBASE_ASSEMBLY.md` §3, `docs/ARCHITECTURE.md` §5 | `tests/test_unit_manifest.py::test_the_rows_are_sorted_by_the_identity_not_by_document_order`, `tests/test_unit_manifest.py::test_a_directory_name_does_not_move_when_an_unrelated_unit_is_added`, `tests/test_reference_edges.py::test_the_golden_tf_bytes_are_unchanged` |

## 11. The gate readers

Owner: `docs/ARCHITECTURE.md` §4.6 and `docs/CODEBASE_ASSEMBLY.md` §7, read through `src/sanity_checks.py`
(`blocks`, `read_tf_files`, `check_round_trip`).

| Rule | Owner | Pin |
|---|---|---|
| One block reader serves every kind a rule reads, so a new block shape uses it rather than writing a second reader | `docs/ARCHITECTURE.md` §4.6, `docs/ARCHITECTURE.md` §1 | `tests/test_round_trip.py::test_the_rule_reads_the_block_set_through_the_gate_reader`, `tests/test_scope_objects.py::test_the_rule_reads_blocks_with_the_one_reader`, `tests/test_commit_actions.py::test_the_rule_reads_action_blocks_with_the_one_reader`, `tests/test_import_blocks.py::test_the_one_reader_reads_both_block_shapes_in_one_pass`, `tests/test_certificate_blocks.py::test_the_rule_reads_the_block_through_the_gate_readers` |
| The same field reader serves the fields inside a container value and the elements of a list value | `src/sanity_checks.py`, `docs/CODEBASE_ASSEMBLY.md` §7 | `tests/test_state_coverage.py::test_a_nested_block_reads_as_an_object_or_a_one_element_list`, `tests/test_protocol_object.py::test_the_gate_reads_a_member_list_as_values_and_not_as_entries`, `tests/test_round_trip.py::test_no_other_block_kind_enters_the_count` |
| The round-trip cross-check reads the block set at the two kinds the reader call states, `('resource', 'import')`, and reads the marked set through `unit_manifest`, so it states no reader, no unit rule and no value of the pair of its own | `docs/ARCHITECTURE.md` §4.6, `src/sanity_checks.py` | `tests/test_round_trip.py::test_the_rule_reads_the_block_set_through_the_gate_reader`, `tests/test_round_trip.py::test_the_rule_states_no_field_name_of_its_own`, `tests/test_round_trip.py::test_the_fact_names_the_kind_the_count_read`, `tests/test_round_trip.py::test_no_other_block_kind_enters_the_count`, `tests/test_round_trip.py::test_the_marked_set_is_read_through_the_row_owner_and_the_rule_states_no_value_of_the_pair` |
| Its fact compares two sets, so its finding is a coverage fact that prints no console line, is a WARN, and leaves the exit code with the rules that read the files | `docs/ARCHITECTURE.md` §4.6 rule 1, `docs/COVERAGE_MATRIX.md` §1 | `tests/test_round_trip.py::test_the_cross_check_finding_is_a_coverage_fact_not_a_broken_output`, `tests/test_round_trip.py::test_the_rule_prints_no_scan_line`, `tests/test_round_trip.py::test_not_run_does_not_change_the_exit_code` |
| A coverage fact that comes from a run is read from the run's ledger, so the scan tests run the pipeline in process | `tests/conftest.py` (test-set fact), `docs/API_CONVERSION_PATH.md` §5, `docs/ARCHITECTURE.md` §4.6 | `tests/test_round_trip.py::test_the_entry_count_is_read_through_the_ledger_and_the_scan_scope_rule`, `tests/test_property_coverage.py::test_measured_reads_equal_the_declared_properties` |
| A field reader reads at the block's own level and stops at the closing quote, or a sub-block field or an escaped quote answers for the block's field | `src/import_blocks.py`, `docs/CODEBASE_ASSEMBLY.md` §7 | `tests/test_import_blocks.py::test_the_one_reader_reads_both_block_shapes_in_one_pass`, `tests/test_import_blocks.py::test_a_block_states_to_then_id`, `tests/test_commit_actions.py::test_a_field_at_the_block_level_is_a_finding` |
| The same reader tells a quoted value from a `var.` reference, so no second rule decides the shape of a field | `src/import_blocks.py`, `src/resource_mapping.py` (`VALUE_VARIABLES`) | `tests/test_sanity_gate.py::test_a_reference_only_field_with_no_value_prints_the_marker`, `tests/test_variables.py::test_the_provider_block_prints_only_the_names_the_table_states` |

## 12. The `.tf` set, the plan check, and the cache

Owner: `docs/CODEBASE_ASSEMBLY.md` §14 for the `.tf` set, `docs/ARCHITECTURE.md` §4.6 for the plan check,
`tests/conftest.py` (`tf_files`) for the shared read.

| Rule | Owner | Pin |
|---|---|---|
| A test that reads the `.tf` set reads it as the gate reads it, keyed by the path from the output directory | `docs/CODEBASE_ASSEMBLY.md` §14, `docs/COVERAGE_MATRIX.md` §Row schema, `src/sanity_checks.py` (`read_tf_files`) | `tests/test_round_trip.py::test_a_tf_file_at_the_root_names_no_unit`, `tests/test_round_trip.py::test_the_block_side_is_read_inside_the_run_s_unit_set` |
| A run that names two units is not read as one file | `docs/CODEBASE_ASSEMBLY.md` §14 | `tests/test_round_trip.py::test_a_tf_file_at_the_root_names_no_unit`, `tests/test_scope_objects.py::test_two_runs_on_the_same_bytes_write_the_same_bytes` |
| A plan check runs with `cwd` on the directory it is given and writes its own cache inside that directory, so the pin that reads a corpus run works on a copy of the output | `docs/ARCHITECTURE.md` §4.6, and the copy rule as a test-set fact in `tests/test_write_path.py` | `tests/test_write_path.py::test_the_plan_check_runs_on_one_directory_per_unit` |
| A validate pin runs the check once per unit directory the run wrote, never at the codebase root, where no configuration file sits | `docs/ARCHITECTURE.md` §4.6, `docs/CODEBASE_ASSEMBLY.md` §14, `docs/GATE_AND_CI.md` | `tests/test_write_path.py::test_the_plan_check_runs_on_one_directory_per_unit`, `tests/test_sanity_gate.py::test_the_two_command_checks_run_once_per_directory_the_run_wrote`, `tests/test_sanity_gate.py::test_the_tflint_check_runs_once_per_unit_directory_and_names_the_directory_it_ran_on` |
| A value the provider constrains in its code, not in the schema JSON, stays outside the static rules and the plan check reports it | `docs/ARCHITECTURE.md` §4.6, `backlog.md`, the open finding | `tests/test_sanity_gate.py::test_the_enabled_rule_set_answers_nothing_on_the_goldens_and_one_fact_on_the_corpus` |
| A fixture a plan pin reads states the accepted value | `tests/test_commit_actions.py` (test-set fact) | `tests/test_commit_actions.py::test_terraform_validate_accepts_an_action_block` |

## 13. The shape tables

Owner: `docs/ARCHITECTURE.md` §4.9, §4.10, §4.11, §4.12 and §4.13, read through `src/resource_mapping.py`
(`PROTOCOL_SHAPE`, `FILTER_SHAPE`, `CERTIFICATE_SHAPE`, `PROFILE_SHAPE`, `LOG_FORWARDING_SHAPE`, `SHAPE_TO_SCHEMA`).
All five tables are in `src/`, and each table's gate rule reads the printed block through the same block reader and
the same field reader, so the §4.6 entry for each rule names the pins that hold its findings.

| Rule | Owner | Pin |
|---|---|---|
| One table for the `protocol` object, one for the filter containers, one for the two certificate containers, one for the seven security profile containers | `docs/ARCHITECTURE.md` §4.9, §4.10, §4.11, §4.12 | `tests/test_protocol_object.py::test_the_shape_table_is_the_measured_provider_shape`, `tests/test_filter_containers.py::test_the_filter_table_is_the_measured_provider_shape`, `tests/test_certificate_blocks.py::test_the_table_states_a_row_for_every_level_the_walk_enters`, `tests/test_profile_blocks.py::test_the_profile_table_is_the_measured_provider_shape` |
| One table for the log forwarding container, read through the same reader and the same field reader | `docs/ARCHITECTURE.md` §4.13 | `tests/test_log_forwarding_blocks.py::test_the_log_forwarding_table_is_the_measured_provider_shape`, `tests/test_log_forwarding_blocks.py::test_the_print_rule_hands_one_field_to_the_shape_rule` |
| The filter containers sit outside the `protocol` object, and a level either table does not state is not read | `docs/ARCHITECTURE.md` §4.10, `docs/VPN_ROUTING_CONFIG_EXAMPLES.md` | `tests/test_protocol_object.py::test_the_shape_table_states_no_row_for_the_level_the_router_records` |
| A new shape-table level needs a row before an emitter, a gate rule or a report can read it | `docs/ARCHITECTURE.md` §4.9, §4.10, §4.12, §4.13, `docs/COVERAGE_MATRIX.md` §Row schema | `tests/test_container_coverage.py::test_every_parse_method_has_a_table_row`, `tests/test_property_coverage.py::test_scan_scope_is_the_entries_a_matrix_row_covers` |
| `SHAPE_TO_SCHEMA` is the one mapping between a table word and the schema word for the shape tables | `docs/ARCHITECTURE.md` §4.9, `src/resource_mapping.py` | `tests/test_multi_vsys_location.py::test_schema_table_matches_provider_shape`, `tests/test_multi_vsys_location.py::test_schema_table_covers_every_emitted_type` |
| A parse method states a path and never spells a field name; the two rules are `_protocol_field_name` and `_protocol_xml_name`, and the exception maps are keyed by the container path | `docs/ARCHITECTURE.md` §4.10, `src/resource_mapping.py` (`XML_NAME_EXCEPTIONS`, `FILTER_XML_NAME_EXCEPTIONS`) | `tests/test_filter_containers.py::test_the_parse_method_states_no_path_of_its_own`, `tests/test_filter_containers.py::test_the_path_keyed_exceptions_are_the_spellings_the_input_uses`, `tests/test_profile_blocks.py::test_the_parse_method_states_no_path_of_its_own`, `tests/test_log_forwarding_blocks.py::test_the_parse_method_states_no_path_of_its_own` |
| All five tables are the same row shape read as `resource_mapping.ShapeTable`, so the readers and the gate helpers take the table as an argument and state no table name in their finding wording | `docs/ARCHITECTURE.md` §4.10, `src/resource_mapping.py` (`ShapeTable`) | `tests/test_property_coverage.py::test_the_fact_name_is_data_read_through_the_owner`, `tests/test_sanity_gate.py::test_the_gate_checks_the_join_through_the_owners`, `tests/test_log_forwarding_blocks.py::test_the_table_object_is_the_route_the_owners_read` |
| One helper group (`_shape_level_findings`, `_shape_field_findings`, `_shape_choice_findings`) serves all five tables | `src/sanity_checks.py`, `docs/ARCHITECTURE.md` §4.9 | `tests/test_sanity_gate.py::test_the_gate_checks_the_join_through_the_owners`, `tests/test_filter_containers.py::test_the_gate_reads_the_choice_at_the_level_the_walk_enters`, `tests/test_certificate_blocks.py::test_the_rule_reads_the_choice_at_the_level_the_walk_enters`, `tests/test_profile_blocks.py::test_the_gate_reads_the_choice_at_the_level_the_walk_enters`, `tests/test_log_forwarding_blocks.py::test_the_gate_reads_the_choice_at_the_level_the_walk_enters` |
| A level the export holds as entries states its row as `string_list`, so the parse reads it as a `[` value and each element as an entry | `docs/ARCHITECTURE.md` §4.11, `src/sanity_checks.py` (`SHAPE_READS_AS`, `SHAPE_LEVELS`) | `tests/test_protocol_object.py::test_member_list_is_the_word_for_a_field_whose_members_are_values`, `tests/test_protocol_object.py::test_the_gate_reads_a_member_list_as_values_and_not_as_entries` |
| `_parse_router` builds the `protocol` dict from the fields the `protocol` row states, and `parse_filter_containers` builds each entry dict from the fields its own row states | `docs/ARCHITECTURE.md` §4.9, §4.10 | `tests/test_filter_containers.py::test_the_parse_reads_the_paths_the_table_states`, `tests/test_filter_containers.py::test_the_emitter_prints_the_fields_the_entry_row_declares`, `tests/test_log_forwarding_blocks.py::test_the_parse_marks_every_entry_it_reads` |
| Field order is the table order, so the order a row states is the order the block prints, and a row change that moves the order moves the goldens | `docs/ARCHITECTURE.md` §4.9, `src/container_coverage.py` | `tests/test_certificate_blocks.py::test_the_block_prints_the_fields_in_the_order_the_row_states`, `tests/test_filter_containers.py::test_the_print_sites_state_no_second_order_rule`, `tests/test_site_data.py::test_the_fields_print_in_the_declared_order`, `tests/test_filter_containers.py::test_the_golden_case_holds_a_real_run_for_the_six_containers`, `tests/test_profile_blocks.py::test_the_emitter_prints_the_fields_the_entry_row_declares`, `tests/test_log_forwarding_blocks.py::test_the_print_prints_the_fields_the_entry_row_declares`, `tests/test_log_forwarding_blocks.py::test_the_golden_case_holds_a_real_run_for_the_container` |
| The print sites that read a table state no order rule of their own, and each print site's rule is held by the pin that reads that site | `docs/ARCHITECTURE.md` §4.9, §4.11, §4.12, §4.13 | `tests/test_filter_containers.py::test_the_print_sites_state_no_second_order_rule`, `tests/test_profile_blocks.py::test_the_profile_print_site_states_no_sort_rule`, `tests/test_log_forwarding_blocks.py::test_the_print_site_states_no_sort_rule` |
| A level that holds no entry has no container row, so the property scan measures nothing for it and the matrix row comes from the table | `docs/ARCHITECTURE.md` §4.9 | `tests/test_protocol_object.py::test_the_gate_reads_a_scalar_level_against_the_row_it_states` |
| An entry inside an entry is not in the scan scope unless a row names the path with the `entry` segment the parent entry is, and the row that holds that segment wins by length | `docs/ARCHITECTURE.md` §4.9, `docs/ARCHITECTURE.md` §3.2 rule 1 | `tests/test_property_coverage.py::test_the_scan_measures_the_area_level_and_not_an_entry_inside_an_entry`, `tests/test_entry_coverage.py::test_longest_matching_row_wins_for_a_sub_shape` |
| The parse method that takes the router element is named in the test helpers that call it for each router, so a new level method must be added there or the corpus checks run no method for it | `tests/test_entry_coverage.py::_parse_every`, `tests/test_multi_vsys_location.py` (test-set fact) | `tests/test_entry_coverage.py::test_every_parse_method_that_reads_entries_marks_them` |
| `selects` is the one place a row states a choice the provider reads as exactly one | `src/resource_mapping.py`, `docs/ARCHITECTURE.md` §4.9 | `tests/test_protocol_object.py::test_the_choice_rows_state_the_choice_the_provider_reads`, `tests/test_filter_containers.py::test_the_choice_rows_are_the_levels_the_provider_reads_as_exactly_one`, `tests/test_protocol_object.py::test_the_choice_rule_reads_a_level_and_an_entry`, `tests/test_profile_blocks.py::test_the_choice_rows_are_the_levels_the_provider_reads_as_exactly_one`, `tests/test_log_forwarding_blocks.py::test_the_choice_rows_are_the_levels_the_provider_reads_as_exactly_one` |
| A profile choice row states its alternatives as its own fields, so the choice is the whole value only for a row that states nothing else; a row that states a field beside its alternatives keeps the level word the schema states for it, which is the same reading `PROTOCOL_SHAPE` has for `protocol/ospfv3/auth_profile` | `docs/ARCHITECTURE.md` §4.12 | `tests/test_profile_blocks.py::test_the_row_scope_is_the_decision_acceptance_states` |
| The choice read is the element's text when the element has text and the child tag when it does not, so one rule reads the profile case and the case the other four tables have; a `selects` key is the spelling the reader looks up, the identity for a choice the export states as the element's text and the `-` spelling for a choice it states as an element under the level, and an alternative the row states as `block` prints as the empty object, the alternative it states as `string` prints as the text itself, and the alternative it states as a level prints as the fields that element holds | `docs/ARCHITECTURE.md` §4.12 | `tests/test_profile_blocks.py::test_the_choice_levels_print_the_one_key_selects_names`, `tests/test_profile_blocks.py::test_the_profile_table_is_the_measured_provider_shape` |
| An entry the choice rule cannot state carries the reason the mapping cannot name a value for it, is marked for the report, and is not put in the printed list, so it prints no block and the property scan counts it on the entry that holds it | `docs/ARCHITECTURE.md` §4.12, §4.13, §3.2 rule 1 | `tests/test_profile_blocks.py::test_an_entry_the_table_cannot_state_prints_no_block`, `tests/test_log_forwarding_blocks.py::test_an_entry_inside_an_entry_list_the_table_cannot_state_prints_no_entry` |
| The profile table states no exception map, so the `-` rule is the whole spelling rule for a profile field name | `docs/ARCHITECTURE.md` §4.12, `src/resource_mapping.py` | `tests/test_profile_blocks.py::test_the_field_names_reach_the_element_names_through_the_one_rule` |
| The entry name is a field of the profile entry row, so the gate rule reads it through the element-name rule and `entry_coverage.name_field` answers the same name for the seven types | `docs/ARCHITECTURE.md` §4.12 | `tests/test_profile_blocks.py::test_the_entry_name_is_the_field_the_entry_row_declares` |
| The three filter levels `terraform validate` refuses to hold more than one state their alternatives as fields and no `selects`, so the choice rule reads nothing for a filter block | `backlog.md`, the open decision | `tests/test_filter_containers.py::test_the_gate_reads_a_match_level_as_leaf_fields_only` |
| A `sensitive` field cannot name itself, so the reader carries the name of the entry that holds the level | `docs/CODEBASE_ASSEMBLY.md` §9, `docs/ARCHITECTURE.md` §4.11 | `tests/test_protocol_object.py::test_a_sensitive_field_is_never_written_as_a_value`, `tests/test_certificate_blocks.py::test_a_sensitive_field_prints_as_the_name_the_entry_names` |
| The row set for the log forwarding container is the export element chain the pinned provider declares, and the entry row is the container element itself, so `LOG_FORWARDING_TABLE.root` names it | `docs/ARCHITECTURE.md` §4.13 | `tests/test_log_forwarding_blocks.py::test_the_row_scope_is_the_decision_acceptance_states` |
| The log forwarding row scope stops at a level the pinned schema declares no attributes for, so `localhost` and `panorama` are fields of the `registration` row and no row stands under them | `docs/ARCHITECTURE.md` §4.13, §4.10 rule 3 | `tests/test_log_forwarding_blocks.py::test_the_row_scope_is_the_decision_acceptance_states` |
| Both log forwarding choice rows answer the pair, so both state `selects`, and no level answered only the path fault, so no log forwarding row states `selects` as an absence | `docs/ARCHITECTURE.md` §4.13 | `tests/test_log_forwarding_blocks.py::test_the_choice_rows_are_the_levels_the_provider_reads_as_exactly_one` |
| The log forwarding table states no exception map, so the `-` rule is the whole spelling rule for its field names | `docs/ARCHITECTURE.md` §4.13 | `tests/test_log_forwarding_blocks.py::test_the_field_names_reach_the_element_names_through_the_one_rule` |
| `sensitive` is empty for every log forwarding row, and every level the gate walk enters has a row under it, so the two findings `log_forwarding_blocks` states cannot fire for this table | `docs/ARCHITECTURE.md` §4.6, §4.13 rule 4 | `tests/test_log_forwarding_blocks.py::test_the_table_states_a_row_for_every_level_the_walk_enters` |
| The log forwarding blocks print in the file the matrix row's `output_file` names, and the comment file, which a run writes only for a report-only area, is no longer written for this container | `docs/CODEBASE_ASSEMBLY.md` §14, `docs/ARCHITECTURE.md` §4.13 | `tests/test_real_or_report.py::test_report_only_areas_go_to_manual_setup_report`, which holds the set today |
| The gate rule for the log forwarding blocks is `log_forwarding_blocks`, read after `profile_blocks` in `CHECK_ORDER`, and it reads the block's resource type through `log_forwarding_path` so it states no type of its own | `docs/ARCHITECTURE.md` §4.13, §4.6 for the position | `tests/test_log_forwarding_blocks.py::test_the_gate_reads_the_run_and_reports_nothing`, `tests/test_log_forwarding_blocks.py::test_the_type_row_lookup_is_the_table_read_the_other_way`, `tests/test_log_forwarding_blocks.py::test_the_table_object_is_the_route_the_owners_read` |
| The container row for `log-settings/profiles` reads `emitted`, so the report section that prints the block for it stops printing | `docs/ARCHITECTURE.md` §4.5, §4.13, `src/container_coverage.py` | `tests/test_real_or_report.py::test_report_only_areas_go_to_manual_setup_report`, `tests/test_log_forwarding_blocks.py::test_the_container_row_names_the_provider_type` |
| `EMITTED_TYPES`, the matrix row and the `LOCATION_SCHEMA` row for `panos_log_forwarding_profile` move in one commit, and the matrix row gains the entry row's fields without the entry name | `docs/ARCHITECTURE.md` §4.13, `docs/COVERAGE_MATRIX.md` §Row schema | `tests/test_resource_mapping.py::test_emitted_types_match_goldens`, `tests/test_resource_mapping.py::test_not_emitted_is_genuinely_present`, `tests/test_multi_vsys_location.py::test_schema_table_covers_every_emitted_type`, `tests/test_property_coverage.py::test_scan_scope_is_the_entries_a_matrix_row_covers`, `tests/test_log_forwarding_blocks.py::test_the_matrix_row_is_the_entry_row`; no pin for the document row: check 2 reads the document against the code table row for row |
| A data source mirrors the type, so the log forwarding table states no data row of its own and `DATA_SOURCE_SCHEMA` is unchanged | `docs/ARCHITECTURE.md` §4.13, `src/resource_mapping.py` (`DATA_SOURCE_SCHEMA`) | `tests/test_data_source_schema.py::test_the_shared_types_mirror_the_resource_shape` |
| The log forwarding fixture is the fixture extended in place with one entry that states one alternative per choice level, so the corpus rows hold their counts | `docs/ARCHITECTURE.md` §4.13, `tests/conftest.py` (`CORPUS_ROWS`) | `tests/test_golden_files.py::test_golden_file_set_matches`, `tests/test_parse_profiles.py::test_parse_log_settings`, `tests/test_log_forwarding_blocks.py::test_the_golden_case_holds_a_real_run_for_the_container` |

## 14. Scope placement and the location sub-block

Owner: `docs/TEMPLATE_STACK_DEPLOYMENT.md` §3 and `src/resource_mapping.py` (`SCOPE_PLACEMENT`, `SCOPE_ANSWER`,
`LOCATION_SCHEMA`).

| Rule | Owner | Pin |
|---|---|---|
| The placement key and the location sub-block are one fact: a new scope type needs both the key and the entry | `docs/TEMPLATE_STACK_DEPLOYMENT.md` §3, `src/resource_mapping.py` | `tests/test_scope_objects.py::test_a_variable_and_a_vsys_place_in_the_scope_the_export_declares`, `tests/test_scope_objects.py::test_a_scope_entry_the_export_places_nowhere_writes_no_block` |
| The emitter reads the placement key as the location, so a new row cannot place itself in a scope it does not name | `docs/TEMPLATE_STACK_DEPLOYMENT.md` §3, `docs/CODEBASE_ASSEMBLY.md` §8 | `tests/test_scope_objects.py::test_a_name_a_block_declares_answers_the_location`, `tests/test_scope_objects.py::test_a_location_name_no_block_declares_is_a_finding` |
| A placement key can only name a sub-block that declares `name` | `docs/CODEBASE_ASSEMBLY.md` §8, `docs/TEMPLATE_STACK_DEPLOYMENT.md` §3 | `tests/test_scope_objects.py::test_a_placement_key_names_a_sub_block_that_can_hold_a_scope_name` |
| A row that states no key answers that its type has no location field for a container name, and the two template-chain rows are read through the four sub-block pin | `docs/TEMPLATE_STACK_DEPLOYMENT.md` §3 | `tests/test_scope_objects.py::test_the_four_panorama_scopes_print_the_empty_sub_block` |
| A config type has no `template_stack` sub-block, so a config entry inside a stack writes no block | `backlog.md`, the open finding | `tests/test_scope_objects.py::test_a_data_block_cannot_answer_a_scope_name` |

## 15. The device fact, the site record, and the README file inventory

Owner: `docs/TEMPLATE_STACK_DEPLOYMENT.md` §4, which names the five owner test modules for the new-site shape.

| Rule | Owner | Pin |
|---|---|---|
| A unit that names no device fact answers for the empty fact, so no output states a device for it | `docs/TEMPLATE_STACK_DEPLOYMENT.md` §4, `src/unit_manifest.py` (`facts_of`) | `tests/test_unit_manifest.py::test_a_template_entry_no_device_names_keeps_the_device_fact_empty` |
| `Shared` in `device_group` stays the parse fallback | `docs/ARCHITECTURE.md` §5 rule 2, `src/naming.py` (`UNNAMED`) | `tests/test_unit_manifest.py::test_the_shared_unit_is_the_unit_with_empty_facts_and_is_named_shared`, `tests/test_unit_manifest.py::test_shared_in_device_group_is_not_a_fact_value`, `tests/test_multi_vsys_location.py::test_shared_is_not_a_device_group` |
| The site record holds no row because the run read no value | `docs/TEMPLATE_STACK_DEPLOYMENT.md` §4, `docs/CODEBASE_ASSEMBLY.md` §9 rule 8 | `tests/test_site_data.py::test_a_unit_that_names_no_device_writes_no_site_row_and_no_tfvars_line`, `tests/test_site_data.py::test_a_name_the_tool_cannot_fill_writes_no_row_and_no_line` |
| `provider.tf` names no `target` for such a unit | `docs/TEMPLATE_STACK_DEPLOYMENT.md` §4 | `tests/test_site_data.py::test_the_provider_block_prints_target_only_for_a_unit_that_names_a_device` |
| Both action blocks name the fact `named_fact` selects | `docs/CODEBASE_ASSEMBLY.md` §10, `src/unit_manifest.py` (`named_fact`) | `tests/test_commit_actions.py::test_named_fact_is_the_one_level_rule`, `tests/test_commit_actions.py::test_a_unit_with_no_device_fact_names_the_fact_the_export_declares`, `tests/test_commit_actions.py::test_an_action_names_the_fact_its_own_unit_declares` |
| The report rule holds for the site record, with the `README.md` file-inventory label as the one exception | `docs/CODEBASE_ASSEMBLY.md` §9, `tests/test_site_data.py` | `tests/test_site_data.py::test_no_report_names_a_field_the_site_data_states`, `tests/test_site_data.py::test_the_readme_names_the_site_files_and_states_no_row` |
| The generated `README.md` names `imports.tf`, `SITE_DATA.json` and `site.auto.tfvars`, and names `target` as a fact the tool names as a variable | `docs/CODEBASE_ASSEMBLY.md` §9, `docs/USAGE_GUIDE.md` | `tests/test_site_data.py::test_the_readme_names_the_site_files_and_states_no_row`, `tests/test_commit_actions.py::test_the_generated_readme_names_the_file_and_the_minimum` |

## 16. The value shape, the reference field, and the naming rule

Owner: `docs/ARCHITECTURE.md` §4.3 and §5, `docs/CODEBASE_ASSEMBLY.md` §5 and §9, `src/resource_mapping.py`
(`VALUE_VARIABLES`), `src/naming.py`.

| Rule | Owner | Pin |
|---|---|---|
| One place decides the shape of a value, read at the print site, and the table must cover every field `LOCATION_SCHEMA` declares | `src/resource_mapping.py` (`VALUE_VARIABLES`), `docs/CODEBASE_ASSEMBLY.md` §9 | `tests/test_site_data.py::test_the_table_covers_every_field_the_location_can_state`, `tests/test_site_data.py::test_the_generator_prints_a_value_through_the_table`, `tests/test_site_data.py::test_the_print_site_keeps_the_value_as_the_fact` |
| A new field a table row maps is read by the emitter, the gate and the `.tfvars` writer through the same table | `docs/CODEBASE_ASSEMBLY.md` §9, `docs/ARCHITECTURE.md` §1 | `tests/test_site_data.py::test_the_gate_reads_the_record_and_its_printed_form_through_site_data`, `tests/test_commit_actions.py::test_the_field_mapping_is_the_one_mapping` |
| `sensitive = true` is the `REFERENCE_ONLY` row's rule alone, so a new shape word is read in the table and not by a name list | `src/resource_mapping.py` (`REFERENCE_ONLY`), `docs/CODEBASE_ASSEMBLY.md` §9 | `tests/test_variables.py::test_a_variable_block_is_sensitive_when_the_table_marks_its_name_reference_only`, `tests/test_variables.py::test_no_provider_block_argument_is_one_the_provider_marks_sensitive`, `tests/test_protocol_object.py::test_the_table_is_the_only_shape_owner` |
| The pin that reads the declaration set reads the fixture through the table and reads the names the table records with no value | `tests/test_variables.py::_reference_names` (test-set fact) | `tests/test_variables.py::test_the_declaration_set_is_the_names_the_run_named`, `tests/test_variables.py::test_the_declaration_set_holds_the_serial_name_only_for_a_run_that_read_a_value_for_it` |
| The commit rule for a word this table states is stated at its owner, `docs/CODEBASE_ASSEMBLY.md` §9 rule 10 | `docs/CODEBASE_ASSEMBLY.md` §9 rule 10 | no pin: a commit rule, held by the two pins named above |
| The §5 naming rule lives in `src/naming.py`; `TerraformGenerator.sanitize_name` is a delegate and the data modules take the rule as an argument | `docs/ARCHITECTURE.md` §5, `src/naming.py` | `tests/test_unit_manifest.py::test_the_manifest_defines_no_second_sanitize_or_naming_rule`, `tests/test_site_data.py::test_site_data_defines_no_second_naming_rule`, `tests/test_commit_actions.py::test_no_module_defines_a_second_naming_rule` |
| One place decides the shape of a reference field, `TerraformGenerator.name_ref`, read at the print site, and the mechanism for a name it cannot resolve is the plain name it returns | `docs/CODEBASE_ASSEMBLY.md` §5, `docs/ARCHITECTURE.md` §4.3 | `tests/test_reference_edges.py::test_the_mechanism_defines_no_writer_and_no_reader`, `tests/test_multi_vsys_location.py::test_interface_reference_stays_inside_its_unit`, `tests/test_dependency_wiring.py::test_vpn_references_and_brown_field_fallback` |
| A write path that runs the naming rule per unit changes the corpus pin lists, not the rule | `docs/CODEBASE_ASSEMBLY.md` §3, `backlog.md` | `tests/test_unit_manifest.py::test_the_reference_names_are_recorded_for_the_referrers_facts`, `tests/test_unit_manifest.py::test_a_name_the_referrers_unit_declares_is_not_recorded` |
| The entry name is never a property, and a row whose provider type declares no `name` reaches the block through `entry_coverage.name_field`, so no emitter, gate rule or test states the field again | `docs/CODEBASE_ASSEMBLY.md` §8, `docs/ARCHITECTURE.md` §1, `docs/COVERAGE_MATRIX.md` §Row schema | `tests/test_scope_objects.py::test_the_parent_record_carries_the_entry_name_through_the_field_the_rule_states`, `tests/test_certificate_blocks.py::test_the_entry_name_is_read_through_the_one_naming_rule`, `tests/test_property_coverage.py::test_the_scan_cannot_see_a_field_the_parse_stored_empty` |
| The credential rule has one statement and one owner document, and `source_fetch.py` is the only tool module that states the environment name | `docs/CODEBASE_ASSEMBLY.md` §11 | `tests/test_variables.py::test_the_generated_block_names_the_environment_the_fetch_layer_reads`, `tests/test_variables.py::test_the_entry_point_names_no_environment_name_of_its_own` |
| The Terraform minimum has one owner, the goldens carry the same value, and the level the action shape needs is a language fact stated separately from the minimum | `src/commit_actions.py` (`TERRAFORM_MINIMUM`), `docs/GATE_AND_CI.md`, `docs/CODEBASE_ASSEMBLY.md` §10 | `tests/test_commit_actions.py::test_the_generated_terraform_block_declares_the_minimum`, `tests/test_commit_actions.py::test_the_action_file_header_states_the_minimum_through_its_owner`, `tests/test_commit_actions.py::test_terraform_validate_accepts_an_action_block` |

## 17. The import position for the rule types

Owner: `docs/CODEBASE_ASSEMBLY.md` §10 and `docs/API_CONVERSION_PATH.md` §3; the F3.5 rulebase decision gates it.

| Rule | Owner | Pin |
|---|---|---|
| The import position for the four `*_policy_rules` types must be the position the live config holds, and the F3.5 rulebase decision gates it | `docs/CODEBASE_ASSEMBLY.md` §10, `docs/API_CONVERSION_PATH.md` §3, `backlog.md`, the open decision | no pin: no block is written for a rule entry until both land |
| The pair the four types write is a unit-set pair read inside the unit directory its own rows name | `docs/CODEBASE_ASSEMBLY.md` §10, `src/rule_data.py` | `tests/test_data_file_gate.py::test_the_rule_data_pair_is_read_inside_the_unit_directory_its_rows_name` |

## 18. The prune action

Owner: `docs/ARCHITECTURE.md` §3.3, `docs/USAGE_GUIDE.md`, `src/provenance.py`.

| Rule | Owner | Pin |
|---|---|---|
| The action reads the record file the run wrote, because the record directory is the output directory and `SOURCE.txt` is a codebase root-set file | `docs/ARCHITECTURE.md` §3.3, `docs/CODEBASE_ASSEMBLY.md` §14 | `tests/test_provenance.py::test_the_prune_reads_the_record_file_and_not_the_records_the_run_built`, `tests/test_write_path.py::test_the_record_directory_is_the_output_directory_for_the_prune` |
| `provenance.prune` decides through `prunable_entries` and builds no path, so no path rule for a record directory can appear in the module that owns the record | `src/provenance.py` | `tests/test_write_path.py::test_the_record_directory_is_the_output_directory_for_the_prune`, `tests/test_provenance.py::test_the_record_round_trips_as_data` |
| A state record references nothing, so it prunes nothing and protects nothing, and the action reads a record file, not one record | `src/provenance.py`, `backlog.md` | `tests/test_provenance.py::test_a_state_record_protects_no_entry_when_the_action_runs`, `tests/test_provenance.py::test_the_prune_reads_a_record_file_with_two_records` |
| `--prune-cache` is an opt-in flag that gates the step, names no part of the layout, so the no-flag scan holds, and it cannot change what the gate counts or the exit code the gate decides | `docs/GATE_AND_CI.md`, `src/provenance.py` | `tests/test_provenance.py::test_a_run_that_does_not_declare_the_action_keeps_the_cache_and_writes_the_same_bytes`, `tests/test_provenance.py::test_the_record_is_not_a_gate_input_and_the_exit_code_is_unchanged`, `tests/test_write_path.py::test_no_flag_names_the_write_path` |

## 19. The splitter

Owner: `docs/DEVICE_GROUP_SPLITTING.md` §The join rule, `src/split_device_groups.py`, `docs/ARCHITECTURE.md` §6.

| Rule | Owner | Pin |
|---|---|---|
| The splitter reads the rules its owners state and defines none of its own: the single writer, the §5 naming rule, the source line as the identity of an entry for its three tables, and the console shape | `docs/DEVICE_GROUP_SPLITTING.md` §The join rule, `src/split_device_groups.py` | `tests/test_split_device_groups.py::test_a_split_file_is_the_text_the_single_writer_writes`, `tests/test_split_device_groups.py::test_the_split_file_name_is_the_naming_rule_applied_to_the_name`, `tests/test_split_device_groups.py::test_the_splitter_tables_are_keyed_by_the_source_line`, `tests/test_split_device_groups.py::test_the_splitter_prints_the_fact_it_read_for_a_file_with_no_device_group_row` |
| It owns its own output path, so it names no builder from `src/write_path.py`, and the writer scan reads the element-writer shape so no module can add a writer of its own | `src/split_device_groups.py`, `docs/ARCHITECTURE.md` §1 | `tests/test_write_path.py::test_the_splitter_writes_through_the_single_writer`, `tests/test_write_path.py::test_one_function_writes_bytes_and_no_other_module_writes_a_file` |
| A file name two entries read to is a refusal, not a numbering, because a numbering depends on the order the entries appear in | `docs/DEVICE_GROUP_SPLITTING.md` §The join rule, `docs/CODEBASE_ASSEMBLY.md` §6 | `tests/test_split_device_groups.py::test_two_names_that_read_one_file_name_are_refused_and_no_file_is_written` |
| The shared merge dedupes the pair at the level the path names, so an entry stays at its own path and one name at two depths is two entries | `docs/DEVICE_GROUP_SPLITTING.md` §The join rule, `src/split_device_groups.py` | `tests/test_split_device_groups.py::test_the_merge_dedupes_the_pair_path_and_name_at_its_own_level`, `tests/test_split_device_groups.py::test_the_merge_keeps_an_entry_at_the_path_it_sits_at` |
| A block prints only when it has a finding, so a run that read rows prints no diagnostic line | `docs/USAGE_GUIDE.md`, `docs/CODEBASE_ASSEMBLY.md` §6 | `tests/test_split_device_groups.py::test_the_run_prints_nothing_new_when_its_table_answers`, `tests/test_split_device_groups.py::test_an_empty_shared_section_writes_no_container` |

## 20. The byte rule

Owner: `docs/ARCHITECTURE.md` §6, stated in `src/write_path.py` (`write_file`).

| Rule | Owner | Pin |
|---|---|---|
| The rule is a byte rule held in the one write function, so the goldens and the no-change tests change with the write path | `docs/ARCHITECTURE.md` §6 | `tests/test_write_path.py::test_the_bytes_a_run_writes_hold_no_cr`, `tests/test_write_path.py::test_two_runs_on_the_same_bytes_write_the_same_bytes_in_the_same_layout`, `tests/test_write_path.py::test_one_function_writes_bytes_and_no_other_module_writes_a_file` |

## 21. Path 2 and the scans that pin an absence

Owner: `docs/ARCHITECTURE.md` §1.1 for the import rule, the flat test rule and the exception table,
`docs/API_CONVERSION_PATH.md` §8 and §7 for the two path 2 modules.

| Rule | Owner | Pin |
|---|---|---|
| A rule that pins an absence by scanning module sources cannot read a source that names the words it forbids, so a scan reads the tool's own modules, and the test name and the module docstring carry none of them | `tests/test_reference_edges.py` (test-set fact), `docs/ARCHITECTURE.md` §1.1 | `tests/test_reference_edges.py::test_the_mechanism_defines_no_writer_and_no_reader`, `tests/test_reference_edges.py::test_the_module_resolves_no_name_and_records_no_name` |
| The scan exceptions are one table, `tests/conftest.py` (`SCAN_ROWS`), read as data, so each scan pin reads its own row and holds no exception list of its own, and `tests/conftest.py` sits outside the set the scans read because it is the test harness | `tests/conftest.py` (`SCAN_ROWS`), named by `docs/ARCHITECTURE.md` §1.1 | `tests/test_reference_edges.py::test_the_scan_table_is_data_with_one_row_shape`, `tests/test_reference_edges.py::test_no_scan_pin_holds_an_exception_of_its_own` |
| The refusal response rows are held as one table, read as data by the pins in both response modules, and no module defines rows of its own | `tests/conftest.py` (`refusal_rows`), named by `docs/ARCHITECTURE.md` §1.1 | `tests/test_layout.py::test_the_indexes_name_every_document_under_them`, `tests/test_api_requests.py::test_one_committed_response_per_request_shape_names_the_request_identity_that_produced_it`, `tests/test_source_fetch.py::test_a_committed_refusal_response_is_refused_for_the_request_that_names_it_and_writes_no_entry` |
| The doc-derived response rows are held as one table, read as data by the pins in both response modules, and no module defines rows of its own, so a pin that reads a doc-derived file reads the shape its row names and states no file name, path or name inside the file | `tests/conftest.py` (`doc_derived_rows`), named by `docs/ARCHITECTURE.md` §1.1 | `tests/test_layout.py::test_the_indexes_name_every_document_under_them`, `tests/test_api_requests.py::test_one_committed_response_per_request_shape_names_the_request_identity_that_produced_it`, `tests/test_api_requests.py::test_each_doc_derived_prolog_names_the_shape_it_shows_the_request_that_produced_it_and_its_content_source`, `tests/test_source_fetch.py::test_a_committed_response_is_read_through_the_injected_producer` |
| Path 2's two modules are read by the pins that scan the `src/` set: the writer scan, the environment-name scan, the console-line scan, and the second-naming-rule scan, so path 2 states no second rule of any kind and each new rule names the module that holds it and the test that pins it | `docs/API_CONVERSION_PATH.md` §7 and §8 | `tests/test_write_path.py::test_one_function_writes_bytes_and_no_other_module_writes_a_file`, `tests/test_variables.py::test_the_entry_point_names_no_environment_name_of_its_own`, `tests/test_container_coverage.py::test_the_console_line_shape_is_stated_in_one_place`, `tests/test_unit_manifest.py::test_the_manifest_defines_no_second_sanitize_or_naming_rule` |

## 22. The cycle fixture (test-set fact)

Owner: `tests/fixtures/reference_cycle.xml`, read through `tests/test_reference_edges.py`; the rule it exercises is
`docs/CODEBASE_ASSEMBLY.md` §5.

| Rule | Owner | Pin |
|---|---|---|
| A cycle test needs two units that each declare a name the other one uses, because the rule resolves a name only inside the unit that declared it | `tests/test_reference_edges.py` (test-set fact), `docs/CODEBASE_ASSEMBLY.md` §5 | `tests/test_reference_edges.py::test_the_cycle_fixture_produces_two_edges_and_one_finding` |
| No committed pair holds that split, so the acyclic rule reads a finding only from a unit the run did not build | `backlog.md`, the open condition | `tests/test_reference_edges.py::test_no_corpus_fixture_produces_a_cycle_finding`, `tests/test_reference_edges.py::test_the_acyclic_rule_reads_a_finding_from_a_unit_the_run_did_not_build` |
| A self-reference is not a cycle, and a unit in a cycle states no rank | `docs/CODEBASE_ASSEMBLY.md` §6, `src/reference_edges.py` | `tests/test_reference_edges.py::test_a_self_reference_cannot_be_a_cycle`, `tests/test_reference_edges.py::test_a_unit_in_a_cycle_states_no_rank` |

## 23. Rules that stayed open

Each rule below is identified here and is not stated here: no owner document states it as a rule, so it cannot move
into an index entry without restating another owner, and it stays in `backlog.md` as an open finding with the reason.
The table names the owner that should state it and the entry that holds it.

No rule is open today, so this section holds no row. The rule it held, the pending shape row that names the piece
that will give its rule an owner, is stated by its owner at `docs/INPUT_SHAPES.md` §3 rule 3, and the pin that holds
the pending half as an absence is named in §1, so the rule is an index entry and `backlog.md` holds no copy of it.

## 24. What this document does not cover

The gate and CI rules are owned by `docs/GATE_AND_CI.md`, and the writing rules are owned by
`docs/WRITING_RULES.md`. Both documents read this document as the owner of the shape-table and write-path rules, so
neither keeps a watch list of its own. `agent-status.md` keeps the status, the links and the recorded measurements,
and states no rule.
