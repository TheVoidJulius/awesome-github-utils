"""Pad strings with characters for formatting."""
import argparse

def pad(text: str, width: int, char: str = " ", align: str = "left") -> str:
    if align == "center":
        return text.center(width, char)
    if align == "right":
        return text.rjust(width, char)
    return text.ljust(width, char)

def main():
    parser = argparse.ArgumentParser(description="Pad strings to width.")
    parser.add_argument("text", help="Text to pad")
    parser.add_argument("-w", "--width", type=int, default=20, help="Total width")
    parser.add_argument("-a", "--align", choices=["left", "right", "center"], default="left")
    parser.add_argument("-c", "--char", default=" ", help="Padding character")
    args = parser.parse_args()
    print(pad(args.text, args.width, args.char, args.align))

if __name__ == "__main__":
    main()
