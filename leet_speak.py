"""Translate standard text into leetspeak (1337)."""
import argparse

LEET_MAP = {
    'a': '4', 'A': '4',
    'e': '3', 'E': '3',
    'i': '1', 'I': '1',
    'o': '0', 'O': '0',
    't': '7', 'T': '7',
    's': '5', 'S': '5',
}

def to_leet(text: str) -> str:
    return "".join(LEET_MAP.get(c, c) for c in text)

def main():
    parser = argparse.ArgumentParser(description="Convert text to leetspeak.")
    parser.add_argument("text", help="Text to convert")
    args = parser.parse_args()
    print(to_leet(args.text))

if __name__ == "__main__":
    main()
