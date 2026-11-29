"""Decode percent-encoded URL strings."""
import urllib.parse
import argparse

def main():
    parser = argparse.ArgumentParser(description="Decode URL string.")
    parser.add_argument("url", help="Encoded URL string")
    args = parser.parse_args()
    print(urllib.parse.unquote_plus(args.url))

if __name__ == "__main__":
    main()
