from credit_card_luhn import luhn_check

def test_luhn_valid():
    assert luhn_check("79927398713") is True

def test_luhn_invalid():
    assert luhn_check("79927398710") is False
