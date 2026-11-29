from caesar_cipher import caesar_cipher

def test_caesar_shift_3():
    assert caesar_cipher("abc", 3) == "def"

def test_caesar_wrap():
    assert caesar_cipher("xyz", 3) == "abc"

def test_caesar_preserve_spaces():
    assert caesar_cipher("hello world", 1) == "ifmmp xpsme"
