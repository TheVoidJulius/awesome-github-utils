"""Blend two HEX colors by weight percentage."""
import argparse

def blend_hex(c1: str, c2: str, ratio: float = 0.5) -> str:
    r1, g1, b1 = int(c1[1:3], 16), int(c1[3:5], 16), int(c1[5:7], 16)
    r2, g2, b2 = int(c2[1:3], 16), int(c2[3:5], 16), int(c2[5:7], 16)
    r = round(r1 * (1 - ratio) + r2 * ratio)
    g = round(g1 * (1 - ratio) + g2 * ratio)
    b = round(b1 * (1 - ratio) + b2 * ratio)
    return f"#{r:02x}{g:02x}{b:02x}"

def main():
    parser = argparse.ArgumentParser(description="Blend two hex colors.")
    parser.add_argument("color1", help="First hex color e.g. #ff0000")
    parser.add_argument("color2", help="Second hex color e.g. #0000ff")
    parser.add_argument("-r", "--ratio", type=float, default=0.5, help="Blend ratio (0.0 to 1.0)")
    args = parser.parse_args()
    print(blend_hex(args.color1, args.color2, args.ratio))

if __name__ == "__main__":
    main()
