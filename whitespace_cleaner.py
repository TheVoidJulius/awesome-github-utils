"""Clean trailing whitespace and normalize newlines."""
import argparse

def clean_text(content: str) -> str:
    lines = [line.rstrip() for line in content.splitlines()]
    return "
".join(lines) + "
"

def main():
    parser = argparse.ArgumentParser(description="Clean trailing whitespace.")
    parser.add_argument("file", help="Path to file")
    args = parser.parse_args()
    with open(args.file, "r", encoding="utf-8") as f:
        cleaned = clean_text(f.read())
    with open(args.file, "w", encoding="utf-8") as f:
        f.write(cleaned)
    print("Cleaned trailing whitespace.")

if __name__ == "__main__":
    main()
