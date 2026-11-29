"""Strip HTML tags using Python html.parser."""
from html.parser import HTMLParser
import sys
import argparse

class TagStripper(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text_parts = []

    def handle_data(self, data):
        self.text_parts.append(data)

    def get_text(self):
        return "".join(self.text_parts)

def strip_tags(html: str) -> str:
    s = TagStripper()
    s.feed(html)
    return s.get_text()

def main():
    parser = argparse.ArgumentParser(description="Extract plain text from HTML.")
    parser.add_argument("file", nargs="?", help="HTML file or stdin")
    args = parser.parse_args()
    raw = open(args.file).read() if args.file else sys.stdin.read()
    print(strip_tags(raw))

if __name__ == "__main__":
    main()
