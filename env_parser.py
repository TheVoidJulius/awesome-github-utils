"""Convert .env file definitions to JSON."""
import json
import argparse

def parse_env(filepath: str) -> dict:
    out = {}
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            stripped = line.strip()
            if not stripped or stripped.startswith("#") or "=" not in stripped:
                continue
            k, v = stripped.split("=", 1)
            out[k.strip()] = v.strip().strip("'\"")
    return out

def main():
    parser = argparse.ArgumentParser(description="Parse .env file to JSON.")
    parser.add_argument("file", help="Path to .env file")
    args = parser.parse_args()
    print(json.dumps(parse_env(args.file), indent=2))

if __name__ == "__main__":
    main()
