"""Filter duplicate lines from text streams while preserving order."""
import sys
import argparse

def deduplicate(lines: list[str]) -> list[str]:
    seen = set()
    result = []
    for line in lines:
        if line not in seen:
            seen.add(line)
            result.append(line)
    return result

def main():
    parser = argparse.ArgumentParser(description="Deduplicate lines from files.")
    parser.add_argument("file", help="File to deduplicate")
    args = parser.parse_args()
    with open(args.file, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for l in deduplicate(lines):
        sys.stdout.write(l)

if __name__ == "__main__":
    main()
