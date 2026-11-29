from binary_converter import text_to_bin, bin_to_text

def test_roundtrip():
    original = "Code"
    binary = text_to_bin(original)
    assert bin_to_text(binary) == original
