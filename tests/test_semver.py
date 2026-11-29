from semver_checker import parse_semver

def test_semver():
    assert parse_semver("1.2.3") == (1, 2, 3)
    assert parse_semver("v2.0.0") == (2, 0, 0)
