"""Extract all markdown links [title](url) from documents."""
import re
import argparse

MD_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")

def extract_links(content: str) -> list[tuple[str, str]]:
    return MD_LINK_RE.findall(content)

def main():
    parser = argparse.ArgumentParser(description="Extract Markdown links from file.")
    parser.add_argument("file", help="Markdown file path")
    args = parser.parse_args()
    for title, url in extract_links(open(args.file, encoding="utf-8").read()):
        print(f"{title} -> {url}")

if __name__ == "__main__":
    main()
