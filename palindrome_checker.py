"""Check if a word or phrase is a palindrome."""
import re
import argparse

def is_palindrome(text: str) -> bool:
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", text).lower()
    return cleaned == cleaned[::-1]

def main():
    parser = argparse.ArgumentParser(description="Check for palindrome phrases.")
    parser.add_argument("text", help="Text to check")
    args = parser.parse_args()
    res = is_palindrome(args.text)
    print(f"Palindrome: {res}")

if __name__ == "__main__":
    main()
