"""Validate ISBN-10 and ISBN-13 identification numbers."""
import argparse

def validate_isbn10(s: str) -> bool:
    digits = [10 if c == 'X' else int(c) for c in s if c.isdigit() or c == 'X']
    if len(digits) != 10:
        return False
    return sum(d * (10 - i) for i, d in enumerate(digits)) % 11 == 0

def validate_isbn13(s: str) -> bool:
    digits = [int(c) for c in s if c.isdigit()]
    if len(digits) != 13:
        return False
    return sum(d * (1 if i % 2 == 0 else 3) for i, d in enumerate(digits)) % 10 == 0

def is_valid_isbn(s: str) -> bool:
    cleaned = s.replace("-", "").replace(" ", "").upper()
    return validate_isbn10(cleaned) or validate_isbn13(cleaned)

def main():
    parser = argparse.ArgumentParser(description="Validate ISBN book numbers.")
    parser.add_argument("isbn", help="ISBN string")
    args = parser.parse_args()
    print(f"Valid ISBN: {is_valid_isbn(args.isbn)}")

if __name__ == "__main__":
    main()
