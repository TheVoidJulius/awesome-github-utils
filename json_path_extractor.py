"""Extract values from nested JSON using dot notation."""
import json
import argparse

def get_path(data, path: str):
    parts = path.split(".")
    curr = data
    for p in parts:
        if isinstance(curr, dict) and p in curr:
            curr = curr[p]
        else:
            return None
    return curr

def main():
    parser = argparse.ArgumentParser(description="Extract nested JSON value.")
    parser.add_argument("file", help="JSON file path")
    parser.add_argument("path", help="Dot-notated path e.g. user.profile.name")
    args = parser.parse_args()
    data = json.load(open(args.file))
    res = get_path(data, args.path)
    print(json.dumps(res, indent=2) if isinstance(res, (dict, list)) else res)

if __name__ == "__main__":
    main()
