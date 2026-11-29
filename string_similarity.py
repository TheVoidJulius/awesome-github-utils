"""Calculate similarity ratio between two strings using difflib."""
import difflib
import argparse

def similarity(s1: str, s2: str) -> float:
    return difflib.SequenceMatcher(None, s1, s2).ratio()

def main():
    parser = argparse.ArgumentParser(description="Calculate similarity ratio between two strings.")
    parser.add_argument("str1", help="First string")
    parser.add_argument("str2", help="Second string")
    args = parser.parse_args()
    ratio = similarity(args.str1, args.str2)
    print(f"Similarity: {ratio * 100:.2f}%")

if __name__ == "__main__":
    main()
