from anagram_finder import are_anagrams

def test_anagrams():
    assert are_anagrams("listen", "silent") is True
    assert are_anagrams("triangle", "integral") is True
    assert are_anagrams("apple", "banana") is False
