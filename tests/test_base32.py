from base32_tool import encode_b32, decode_b32

def test_base32():
    msg = "Hello World"
    assert decode_b32(encode_b32(msg)) == msg
