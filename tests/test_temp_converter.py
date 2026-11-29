from temp_converter import c_to_f, f_to_c, c_to_k

def test_conversions():
    assert c_to_f(0) == 32.0
    assert c_to_f(100) == 212.0
    assert f_to_c(32) == 0.0
    assert c_to_k(0) == 273.15
