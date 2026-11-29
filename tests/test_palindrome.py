from palindrome_checker import is_palindrome

def test_palindrome_word():
    assert is_palindrome("racecar") is True
    assert is_palindrome("python") is False

def test_palindrome_phrase():
    assert is_palindrome("A man, a plan, a canal: Panama") is True
