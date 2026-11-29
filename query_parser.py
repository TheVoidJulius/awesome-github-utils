"""Parse URL query strings into JSON dictionaries."""
from urllib.parse import parse_qs
import json
import argparse

def parse_query_string(qs: str) -> dict:
    if qs.startswith("?"):
        qs = qs[1:]
    return parse_qs(qs)

def main():
    parser = argparse.ArgumentParser(description="Parse URL query string to JSON.")
    parser.add_argument("query", help="Query string (e.g. 'a=1&b=2')")
    args = parser.parse_args()
    print(json.dumps(parse_query_string(args.query), indent=2))

if __name__ == "__main__":
    main()
