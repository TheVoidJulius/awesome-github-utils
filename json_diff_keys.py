"""Compare key differences between two JSON objects."""
import json
import argparse

def compare_keys(j1: dict, j2: dict) -> dict:
    k1 = set(j1.keys())
    k2 = set(j2.keys())
    return {
        "common": sorted(list(k1 & k2)),
        "only_in_first": sorted(list(k1 - k2)),
        "only_in_second": sorted(list(k2 - k1))
    }

def main():
    parser = argparse.ArgumentParser(description="Compare keys between two JSON files.")
    parser.add_argument("file1", help="First JSON file")
    parser.add_argument("file2", help="Second JSON file")
    args = parser.parse_args()
    f1 = json.load(open(args.file1))
    f2 = json.load(open(args.file2))
    print(json.dumps(compare_keys(f1, f2), indent=2))

if __name__ == "__main__":
    main()
