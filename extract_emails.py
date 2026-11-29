"""Extract email addresses from text."""
import re
import argparse

EMAIL_REGEX = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"

def extract_emails(text: str) -> list[str]:
    return sorted(set(re.findall(EMAIL_REGEX, text)))

def main():
    parser = argparse.ArgumentParser(description="Extract email addresses from file or text.")
    parser.add_argument("file", help="Input file path")
    args = parser.parse_args()
    with open(args.file, "r", encoding="utf-8", errors="ignore") as f:
        for email in extract_emails(f.read()):
            print(email)

if __name__ == "__main__":
    main()
