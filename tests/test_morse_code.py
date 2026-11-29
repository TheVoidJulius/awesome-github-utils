from morse_code import to_morse

def test_morse_sos():
    assert to_morse("SOS") == "... --- ..."

def test_morse_hello():
    assert to_morse("HI") == ".... .."
