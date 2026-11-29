"""Sort keys recursively in JSON documents."""
import json
import sys
import argparse

def sort_keys(obj):
    if isinstance(obj, dict):
        return {k: sort_keys(v) for k, v in sorted(obj.items())}
    if isinstance(obj, list):
        return [sort_keys(item) for item in obj]
    return obj

def main():
    parser = argparse.ArgumentParser(description="Sort JSON keys alphabetically.")
    parser.add_argument("file", nargs="?", help="JSON file or stdin")
    args = parser.parse_args()
    raw = open(args.file).read() if args.file else sys.stdin.read()
    data = json.loads(raw)
    print(json.dumps(sort_keys(data), indent=2))

if __name__ == "__main__":
    main()
