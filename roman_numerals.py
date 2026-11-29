"""Convert integers to Roman numerals and back."""
import argparse

VAL_MAP = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
]

def to_roman(num: int) -> str:
    res = []
    for val, sym in VAL_MAP:
        while num >= val:
            res.append(sym)
            num -= val
    return "".join(res)

def main():
    parser = argparse.ArgumentParser(description="Convert integers to Roman numerals.")
    parser.add_argument("number", type=int, help="Integer to convert")
    args = parser.parse_args()
    print(to_roman(args.number))

if __name__ == "__main__":
    main()
