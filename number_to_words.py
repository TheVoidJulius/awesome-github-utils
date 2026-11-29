"""Convert numbers (0-999) to English words."""
import argparse

ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
        "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
        "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

def spell_number(n: int) -> str:
    if n < 20:
        return ONES[n]
    if n < 100:
        rem = n % 10
        return TENS[n // 10] + ("-" + ONES[rem] if rem else "")
    if n < 1000:
        rem = n % 100
        return ONES[n // 100] + " hundred" + (" and " + spell_number(rem) if rem else "")
    return str(n)

def main():
    parser = argparse.ArgumentParser(description="Spell small integers into words.")
    parser.add_argument("number", type=int, help="Number to spell")
    args = parser.parse_args()
    print(spell_number(args.number))

if __name__ == "__main__":
    main()
