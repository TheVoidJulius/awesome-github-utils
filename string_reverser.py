"""Reverse strings by characters or words."""
import argparse

def reverse_chars(s: str) -> str:
    return s[::-1]

def reverse_words(s: str) -> str:
    return " ".join(reversed(s.split()))

def main():
    parser = argparse.ArgumentParser(description="Reverse characters or words.")
    parser.add_argument("text", help="Text to reverse")
    parser.add_argument("--words", action="store_true", help="Reverse words instead of characters")
    args = parser.parse_args()
    if args.words:
        print(reverse_words(args.text))
    else:
        print(reverse_chars(args.text))

if __name__ == "__main__":
    main()
