"""Strip Unicode emoji characters from strings."""
import re
import argparse

EMOJI_RE = re.compile(r"[𐀀-􏿿]", flags=re.UNICODE)

def remove_emojis(text: str) -> str:
    return EMOJI_RE.sub("", text)

def main():
    parser = argparse.ArgumentParser(description="Strip emojis from text.")
    parser.add_argument("text", help="Text to clean")
    args = parser.parse_args()
    print(remove_emojis(args.text))

if __name__ == "__main__":
    main()
