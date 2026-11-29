"""Extract HTTP/HTTPS URLs from raw text."""
import re
import argparse

URL_REGEX = r"https?://(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}(?:/[^\s]*)?"

def extract_urls(text: str) -> list[str]:
    return sorted(set(re.findall(URL_REGEX, text)))

def main():
    parser = argparse.ArgumentParser(description="Extract URLs from a file.")
    parser.add_argument("file", help="Path to text file")
    args = parser.parse_args()
    with open(args.file, "r", encoding="utf-8", errors="ignore") as f:
        for url in extract_urls(f.read()):
            print(url)

if __name__ == "__main__":
    main()
