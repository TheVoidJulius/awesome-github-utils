"""Encode and decode HTML special entities."""
import html
import argparse

def main():
    parser = argparse.ArgumentParser(description="Encode or decode HTML entities.")
    parser.add_argument("action", choices=["encode", "decode"])
    parser.add_argument("text", help="Text to convert")
    args = parser.parse_args()
    if args.action == "encode":
        print(html.escape(args.text))
    else:
        print(html.unescape(args.text))

if __name__ == "__main__":
    main()
