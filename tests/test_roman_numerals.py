from roman_numerals import to_roman

def test_roman_basic():
    assert to_roman(3) == "III"
    assert to_roman(4) == "IV"
    assert to_roman(9) == "IX"
    assert to_roman(2026) == "MMXXVI"
