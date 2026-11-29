from title_case import to_title_case

def test_title_case():
    assert to_title_case("the lord of the rings") == "The Lord of the Rings"
    assert to_title_case("a tale of two cities") == "A Tale of Two Cities"
