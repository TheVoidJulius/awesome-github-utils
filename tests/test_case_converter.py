from case_converter import to_snake, to_kebab, to_camel, to_pascal

def test_to_snake():
    assert to_snake("helloWorld") == "hello_world"

def test_to_kebab():
    assert to_kebab("HelloWorld") == "hello-world"

def test_to_camel():
    assert to_camel("hello_world") == "helloWorld"

def test_to_pascal():
    assert to_pascal("hello_world") == "HelloWorld"
