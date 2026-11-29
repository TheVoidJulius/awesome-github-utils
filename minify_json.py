"""Minify JSON content into compact form."""
import json
import sys
import argparse

def minify_json(content: str) -> str:
    data = json.loads(content)
    return json.dumps(data, separators=(",", ":"))

def main():
    parser = argparse.ArgumentParser(description="Minify JSON content.")
    parser.add_argument("file", nargs="?", help="JSON file or stdin")
    args = parser.parse_args()
    text = open(args.file).read() if args.file else sys.stdin.read()
    print(minify_json(text))

if __name__ == "__main__":
    main()
