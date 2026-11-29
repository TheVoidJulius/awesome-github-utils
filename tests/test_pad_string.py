from pad_string import pad

def test_pad_left():
    assert pad("test", 6, char="0", align="left") == "test00"

def test_pad_right():
    assert pad("test", 6, char="0", align="right") == "00test"
