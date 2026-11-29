"""Pick random lines or items from files."""
import random
import argparse

def pick_random(filepath: str, n: int = 1) -> list[str]:
    with open(filepath, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    return random.sample(lines, min(n, len(lines)))

def main():
    parser = argparse.ArgumentParser(description="Pick random items from file.")
    parser.add_argument("file", help="File with lines to choose from")
    parser.add_argument("-n", "--count", type=int, default=1, help="Items to select")
    args = parser.parse_args()
    for item in pick_random(args.file, args.count):
        print(item)

if __name__ == "__main__":
    main()
