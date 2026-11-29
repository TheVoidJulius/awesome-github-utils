"""Validate hex color codes."""
import re
import argparse

HEX_RE = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")

def is_valid_hex_color(code: str) -> bool:
    return bool(HEX_RE.match(code.strip()))

def main():
    parser = argparse.ArgumentParser(description="Validate hex color strings.")
    parser.add_argument("color", help="Color code to validate e.g. #336699")
    args = parser.parse_args()
    print(f"Valid hex: {is_valid_hex_color(args.color)}")

if __name__ == "__main__":
    main()
