# Virtual Wire Configurations
# Each wire names the pair of interfaces it connects.

resource "panos_virtual_wire" "vw_office_224677db" {
  location = {
    template = {
      name = "Shared"
    }
  }
  name = "vw-office"
  interface1 = panos_ethernet_interface.ethernet1_1_d74b05bd.name
  interface2 = panos_ethernet_interface.ethernet1_2_ff1cc5a5.name
}

