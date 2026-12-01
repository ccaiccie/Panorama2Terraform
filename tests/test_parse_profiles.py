"""Unit tests for PanoramaParser profile parse methods.

Order decision (`docs/ARCHITECTURE.md` §4.4): the pin that asserts a list of names holds the document order the
policy-chain rule states, so the asserted list is the order the fixture names its entries. The pin reads one
profile by name, so it also states the uniqueness rule the name-keyed read depends on: it holds one row per name
only when the fixture names each profile once.

The keys the method answers are the entry rows of the shape table, so the pin reads them through
`resource_mapping.PROFILE_PATHS` and states no path of its own; the read, the marks and the print are pinned by
`tests/test_profile_blocks.py`.
"""

import resource_mapping
from conftest import FIXTURES_DIR


def _parser(make_parser, fixture_name):
    return make_parser(fixture_name)


def test_parse_security_profiles(make_parser, xml_input_module):
    p = _parser(make_parser, "security_profiles.xml")
    profiles = p.parse_security_profiles()

    # The six keys are the six entry rows, read through the table, and each holds the entries that container names.
    assert list(profiles) == list(resource_mapping.PROFILE_PATHS), list(profiles)
    source = xml_input_module.parse_xml(FIXTURES_DIR / "security_profiles.xml")
    for path in resource_mapping.PROFILE_PATHS:
        names = [entry.get("name") for entry in source.root.findall(f".//{path}/entry")]
        assert len(names) == len(set(names)), "the fixture names each profile once, so one name reads one row"
        assert [entry["name"] for entry in profiles[path]] == names, (path, names)


def test_parse_security_profile_groups(make_parser):
    p = _parser(make_parser, "security_profile_groups.xml")
    groups = p.parse_security_profile_groups()
    assert len(groups) == 1
    group = groups[0]
    assert group["name"] == "Strict-Profile"
    assert group["virus"] == ["AV-Default"]
    assert group["spyware"] == ["SPY-Default"]
    assert group["vulnerability"] == ["VULN-Default"]
    assert group["url_filtering"] == ["URL-Default"]
    assert group["file_blocking"] == []
    assert group["wildfire_analysis"] == []


def test_parse_zone_protection_profiles(make_parser):
    p = _parser(make_parser, "zone_protection_profiles.xml")
    profiles = p.parse_zone_protection_profiles()
    assert len(profiles) == 1
    assert profiles[0]["name"] == "ZPP-Default"
    assert profiles[0]["description"] == "Default zone protection"


def test_parse_log_settings(make_parser):
    p = _parser(make_parser, "log_settings.xml")
    profiles = p.parse_log_settings()
    assert len(profiles) == 1
    assert profiles[0]["name"] == "Log-To-SIEM"
    assert profiles[0]["description"] == "Forward logs to SIEM"


def test_parse_qos_profiles(make_parser):
    p = _parser(make_parser, "qos_profiles.xml")
    profiles = p.parse_qos_profiles()
    assert len(profiles) == 1
    assert profiles[0]["name"] == "QOS-Default"
    assert profiles[0]["class_bandwidth_type"] == {
        "Class-1": {"priority": "high"},
        "Class-2": {"priority": "low"},
    }


def test_parse_tunnel_monitor_profiles(make_parser):
    p = _parser(make_parser, "tunnel_monitor_profiles.xml")
    profiles = p.parse_tunnel_monitor_profiles()
    assert len(profiles) == 1
    assert profiles[0]["name"] == "TM-Default"
    assert profiles[0]["interval"] == "30"
    assert profiles[0]["threshold"] == "3"
    assert profiles[0]["action"] == "reset"


def test_parse_pbf_monitor_profiles(make_parser):
    """PBF path monitoring profiles (F2.9): the panos_monitor_profile source.

    A different PAN-OS object from the IPsec tunnel monitor profile; the v2
    action is an enum (wait-recover | fail-over).
    """
    p = _parser(make_parser, "pbf_monitor_profiles.xml")
    profiles = p.parse_pbf_monitor_profiles()
    by_name = {prof["name"]: prof for prof in profiles}
    assert len(by_name) == len(profiles), "the fixture names each profile once, so the name-keyed read holds one row"
    assert list(by_name) == ["PM-Branch", "PM-HQ"]

    branch = by_name["PM-Branch"]
    assert branch["action"] == "wait-recover"
    assert branch["interval"] == "10"
    assert branch["threshold"] == "5"

    hq = by_name["PM-HQ"]
    assert hq["action"] == "fail-over"
    assert hq["interval"] == "30"
    assert hq["threshold"] == "3"
