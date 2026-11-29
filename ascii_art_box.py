"""Wrap text strings in ASCII art boxes."""
import argparse

def wrap_box(text: str) -> str:
    lines = text.splitlines() or [""]
    max_w = max(len(l) for l in lines)
    border = "+" + "-" * (max_w + 2) + "+"
    boxed = [border]
    for line in lines:
        boxed.append(f"| {line.ljust(max_w)} |")
    boxed.append(border)
    return "
".join(boxed)

def main():
    parser = argparse.ArgumentParser(description="Wrap text in ASCII box.")
    parser.add_argument("text", help="Text to frame")
    args = parser.parse_args()
    print(wrap_box(args.text))

if __name__ == "__main__":
    main()
