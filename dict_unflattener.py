"""Unflatten dot-notated dictionary into nested structure."""
import json
import argparse

def unflatten_dict(d: dict, sep: str = ".") -> dict:
    result = {}
    for k, v in d.items():
        parts = k.split(sep)
        curr = result
        for p in parts[:-1]:
            curr = curr.setdefault(p, {})
        curr[parts[-1]] = v
    return result

def main():
    parser = argparse.ArgumentParser(description="Unflatten dot-notated JSON.")
    parser.add_argument("file", help="JSON file")
    args = parser.parse_args()
    data = json.load(open(args.file))
    print(json.dumps(unflatten_dict(data), indent=2))

if __name__ == "__main__":
    main()
