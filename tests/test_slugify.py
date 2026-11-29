from slugify import slugify

def test_slugify_basic():
    assert slugify("Hello World") == "hello-world"

def test_slugify_special_chars():
    assert slugify("Hello, World! @2026") == "hello-world-2026"

def test_slugify_multiple_spaces():
    assert slugify("Python   and   Rust") == "python-and-rust"
