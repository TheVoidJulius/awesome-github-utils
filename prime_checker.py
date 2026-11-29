"""Check prime numbers and prime factorization."""
import math
import argparse

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n: int) -> list[int]:
    factors = []
    d = 2
    while d * d <= n:
        while (n % d) == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def main():
    parser = argparse.ArgumentParser(description="Check primality and factorize integers.")
    parser.add_argument("number", type=int, help="Integer to test")
    args = parser.parse_args()
    print(f"Is prime: {is_prime(args.number)}")
    print(f"Prime factors: {prime_factors(args.number)}")

if __name__ == "__main__":
    main()
