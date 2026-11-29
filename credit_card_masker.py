"""Mask credit card numbers keeping only last 4 digits visible."""
import re
import argparse

def mask_card(num: str) -> str:
    digits = re.sub(r"\D", "", num)
    if len(digits) < 4:
        return num
    return "*" * (len(digits) - 4) + digits[-4:]

def main():
    parser = argparse.ArgumentParser(description="Mask credit card number.")
    parser.add_argument("number", help="Credit card number string")
    args = parser.parse_args()
    print(mask_card(args.number))

if __name__ == "__main__":
    main()
