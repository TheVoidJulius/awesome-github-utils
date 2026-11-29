from color_hex_validator import is_valid_hex_color

def test_valid_hex():
    assert is_valid_hex_color("#fff") is True
    assert is_valid_hex_color("#123456") is True
    assert is_valid_hex_color("invalid") is False
