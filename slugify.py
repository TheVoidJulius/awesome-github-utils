"""Convert strings into URL-safe slugs."""
import re
import argparse

def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"[-\s]+", "-", text)

def main():
    parser = argparse.ArgumentParser(description="Convert strings into URL-safe slugs.")
    parser.add_argument("text", help="Text to slugify")
    args = parser.parse_args()
    print(slugify(args.text))

if __name__ == "__main__":
    main()
