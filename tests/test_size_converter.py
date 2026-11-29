from size_converter import format_bytes

def test_bytes():
    assert format_bytes(500) == "500.00 B"
    assert format_bytes(1024) == "1.00 KiB"
    assert format_bytes(1048576) == "1.00 MiB"
