"""Truncate text to a maximum character length."""
import argparse

def truncate(text: str, max_len: int = 50, ellipsis: str = "...") -> str:
    if len(text) <= max_len:
        return text
    return text[:max_len - len(ellipsis)] + ellipsis

def main():
    parser = argparse.ArgumentParser(description="Truncate text strings.")
    parser.add_argument("text", help="Text to truncate")
    parser.add_argument("-l", "--limit", type=int, default=50, help="Max length")
    args = parser.parse_args()
    print(truncate(args.text, args.limit))

if __name__ == "__main__":
    main()
