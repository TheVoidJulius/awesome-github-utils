"""Convert between hexadecimal representation and ASCII strings."""
import argparse

def hex_to_ascii(hex_str: str) -> str:
    cleaned = hex_str.replace(" ", "").replace("0x", "")
    return bytes.fromhex(cleaned).decode("utf-8", errors="replace")

def ascii_to_hex(text: str) -> str:
    return text.encode("utf-8").hex()

def main():
    parser = argparse.ArgumentParser(description="Convert between Hex and ASCII.")
    parser.add_argument("value", help="Input value")
    parser.add_argument("--to-hex", action="store_true", help="Convert ASCII to hex")
    args = parser.parse_args()
    if args.to_hex:
        print(ascii_to_hex(args.value))
    else:
        print(hex_to_ascii(args.value))

if __name__ == "__main__":
    main()
