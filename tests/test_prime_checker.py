from prime_checker import is_prime, prime_factors

def test_primes():
    assert is_prime(2) is True
    assert is_prime(17) is True
    assert is_prime(4) is False
    assert is_prime(1) is False

def test_factors():
    assert prime_factors(12) == [2, 2, 3]
    assert prime_factors(25) == [5, 5]
