from credit_card_masker import mask_card

def test_mask():
    assert mask_card("1234567812345678") == "************5678"
    assert mask_card("123") == "123"
