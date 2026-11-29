"""Apply the ROT13 substitution cipher."""
import codecs
import argparse

def rot13(text: str) -> str:
    return codecs.encode(text, "rot_13")

def main():
    parser = argparse.ArgumentParser(description="Apply ROT13 cipher.")
    parser.add_argument("text", help="Text to encode or decode")
    args = parser.parse_args()
    print(rot13(args.text))

if __name__ == "__main__":
    main()
