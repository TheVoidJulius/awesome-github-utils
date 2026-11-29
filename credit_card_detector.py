"""Identify credit card brand by IIN/BIN prefix."""
import re
import argparse

def detect_brand(num: str) -> str:
    clean = re.sub(r"\D", "", num)
    if clean.startswith("4"):
        return "Visa"
    if 51 <= int(clean[:2] or 0) <= 55 or 2221 <= int(clean[:4] or 0) <= 2720:
        return "Mastercard"
    if clean.startswith(("34", "37")):
        return "American Express"
    if clean.startswith(("6011", "65")) or clean.startswith("644"):
        return "Discover"
    return "Unknown Brand"

def main():
    parser = argparse.ArgumentParser(description="Detect credit card brand.")
    parser.add_argument("number", help="Card number")
    args = parser.parse_args()
    print(detect_brand(args.number))

if __name__ == "__main__":
    main()
