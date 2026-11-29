from mac_address_formatter import format_mac

def test_mac_colon():
    assert format_mac("001422012345", "colon") == "00:14:22:01:23:45"

def test_mac_dash():
    assert format_mac("001422012345", "dash") == "00-14-22-01-23-45"
