"""Perform regex substitution on text files or input."""
import re
import sys
import argparse

def main():
    parser = argparse.ArgumentParser(description="Regex search and replace.")
    parser.add_argument("pattern", help="Regex pattern")
    parser.add_argument("replacement", help="Replacement string")
    parser.add_argument("file", nargs="?", help="Input file (reads stdin if omitted)")
    args = parser.parse_args()
    raw = open(args.file).read() if args.file else sys.stdin.read()
    print(re.sub(args.pattern, args.replacement, raw))

if __name__ == "__main__":
    main()
