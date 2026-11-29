from truncate_text import truncate

def test_truncate():
    assert truncate("Hello World", max_len=8) == "Hello..."
    assert truncate("Short", max_len=10) == "Short"
