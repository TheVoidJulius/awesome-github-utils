"""Test if two strings are anagrams."""
import argparse

def are_anagrams(s1: str, s2: str) -> bool:
    clean1 = sorted(c.lower() for c in s1 if c.isalnum())
    clean2 = sorted(c.lower() for c in s2 if c.isalnum())
    return clean1 == clean2

def main():
    parser = argparse.ArgumentParser(description="Check if two strings are anagrams.")
    parser.add_argument("str1", help="First string")
    parser.add_argument("str2", help="Second string")
    args = parser.parse_args()
    print(f"Are anagrams: {are_anagrams(args.str1, args.str2)}")

if __name__ == "__main__":
    main()
