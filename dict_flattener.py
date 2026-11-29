"""Flatten nested dictionaries into dot notation."""
import json
import argparse

def flatten_dict(d: dict, parent_key: str = "", sep: str = ".") -> dict:
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)

def main():
    parser = argparse.ArgumentParser(description="Flatten nested JSON to dot keys.")
    parser.add_argument("file", help="JSON file")
    args = parser.parse_args()
    data = json.load(open(args.file))
    print(json.dumps(flatten_dict(data), indent=2))

if __name__ == "__main__":
    main()
