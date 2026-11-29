"""Wrap text paragraphs cleanly at a fixed width."""
import textwrap
import argparse

def main():
    parser = argparse.ArgumentParser(description="Wrap text at column width.")
    parser.add_argument("text", help="Text to wrap")
    parser.add_argument("-w", "--width", type=int, default=70, help="Column width")
    args = parser.parse_args()
    print(textwrap.fill(args.text, width=args.width))

if __name__ == "__main__":
    main()
