from dict_flattener import flatten_dict

def test_flatten():
    nested = {"a": {"b": {"c": 1}}, "d": 2}
    flat = flatten_dict(nested)
    assert flat["a.b.c"] == 1
    assert flat["d"] == 2
