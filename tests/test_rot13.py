from rot13_tool import rot13

def test_rot13_basic():
    assert rot13("Hello") == "Uryyb"

def test_rot13_symmetric():
    text = "The quick brown fox"
    assert rot13(rot13(text)) == text
