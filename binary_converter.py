"""Convert text to 8-bit binary strings and back."""
import argparse

def text_to_bin(s: str) -> str:
    return " ".join(f"{ord(c):08b}" for c in s)

def bin_to_text(b: str) -> str:
    return "".join(chr(int(byte, 2)) for byte in b.split())

def main():
    parser = argparse.ArgumentParser(description="Convert text to/from binary representation.")
    parser.add_argument("text", help="Input string")
    parser.add_argument("--decode", action="store_true", help="Decode binary to text")
    args = parser.parse_args()
    if args.decode:
        print(bin_to_text(args.text))
    else:
        print(text_to_bin(args.text))

if __name__ == "__main__":
    main()
