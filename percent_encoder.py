"""URL percent-encoding and decoding tool."""
import urllib.parse
import argparse

def main():
    parser = argparse.ArgumentParser(description="URL percent-encode or decode.")
    parser.add_argument("action", choices=["encode", "decode"])
    parser.add_argument("text", help="String to convert")
    args = parser.parse_args()
    if args.action == "encode":
        print(urllib.parse.quote(args.text))
    else:
        print(urllib.parse.unquote(args.text))

if __name__ == "__main__":
    main()
