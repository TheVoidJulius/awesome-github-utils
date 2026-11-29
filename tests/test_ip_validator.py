from ip_validator import inspect_ip

def test_valid_ipv4():
    res = inspect_ip("192.168.1.1")
    assert res["valid"] is True
    assert res["is_private"] is True

def test_loopback():
    res = inspect_ip("127.0.0.1")
    assert res["is_loopback"] is True

def test_invalid_ip():
    assert inspect_ip("999.999.999.999")["valid"] is False
