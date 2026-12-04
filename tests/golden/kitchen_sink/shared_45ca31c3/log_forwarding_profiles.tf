# Log forwarding profiles

resource "panos_log_forwarding_profile" "log_to_siem_afccf43a" {
  location = {
    shared = {}
  }
  name = "Log-To-SIEM"
  description = "Forward logs to SIEM"
}

