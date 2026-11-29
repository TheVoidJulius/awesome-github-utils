"""Validate and parse URLs."""
from urllib.parse import urlparse
import argparse

def validate_url(url: str) -> dict:
    parsed = urlparse(url)
    is_valid = bool(parsed.scheme in ("http", "https") and parsed.netloc)
    return {
        "valid": is_valid,
        "scheme": parsed.scheme,
        "host": parsed.netloc,
        "path": parsed.path,
        "query": parsed.query,
    }

def main():
    parser = argparse.ArgumentParser(description="Validate and parse URLs.")
    parser.add_argument("url", help="URL to validate")
    args = parser.parse_args()
    res = validate_url(args.url)
    for k, v in res.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()
