"""Validate number strings with the Luhn checksum algorithm."""
import argparse

def luhn_check(num_str: str) -> bool:
    digits = [int(c) for c in num_str if c.isdigit()]
    if not digits:
        return False
    checksum = 0
    reverse_digits = digits[::-1]
    for i, d in enumerate(reverse_digits):
        if i % 2 == 1:
            doubled = d * 2
            checksum += doubled - 9 if doubled > 9 else doubled
        else:
            checksum += d
    return checksum % 10 == 0

def main():
    parser = argparse.ArgumentParser(description="Check number validity via Luhn algorithm.")
    parser.add_argument("number", help="Number string to test")
    args = parser.parse_args()
    valid = luhn_check(args.number)
    print(f"Luhn valid: {valid}")

if __name__ == "__main__":
    main()
