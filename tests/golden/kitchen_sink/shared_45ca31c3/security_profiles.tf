# Security profile containers (F15.1)

resource "panos_file_blocking_security_profile" "fb_default_288ee410" {
  location = {
    shared = {}
  }
  name = "FB-Default"
  description = "Default file blocking"
}

resource "panos_anti_spyware_security_profile" "spy_default_6a3d0c49" {
  location = {
    shared = {}
  }
  name = "SPY-Default"
  description = "Default spyware"
}

resource "panos_url_filtering_security_profile" "url_default_6786c5ce" {
  location = {
    shared = {}
  }
  name = "URL-Default"
  description = "Default URL filtering"
}

resource "panos_antivirus_security_profile" "av_default_e8ddb582" {
  location = {
    shared = {}
  }
  name = "AV-Default"
  description = "Default antivirus"
}

resource "panos_vulnerability_security_profile" "vuln_default_ed8d8a10" {
  location = {
    shared = {}
  }
  name = "VULN-Default"
  description = "Default vulnerability"
}

resource "panos_wildfire_analysis_security_profile" "wf_default_b561d090" {
  location = {
    shared = {}
  }
  name = "WF-Default"
  description = "Default WildFire"
}

resource "panos_zone_protection_profile" "zpp_default_057536f1" {
  location = {
    template = {
      name = "Shared"
    }
  }
  name = "ZPP-Default"
  description = "Default zone protection"
}

