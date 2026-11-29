"""Convert strings to standard Title Case."""
import argparse

LOWERCASE_WORDS = {"a", "an", "the", "and", "but", "or", "for", "nor", "on", "at", "to", "by", "in", "of"}

def to_title_case(title: str) -> str:
    words = title.split()
    if not words:
        return ""
    result = []
    for i, w in enumerate(words):
        if i == 0 or i == len(words) - 1 or w.lower() not in LOWERCASE_WORDS:
            result.append(w.capitalize())
        else:
            result.append(w.lower())
    return " ".join(result)

def main():
    parser = argparse.ArgumentParser(description="Convert strings to Title Case.")
    parser.add_argument("text", help="Input text")
    args = parser.parse_args()
    print(to_title_case(args.text))

if __name__ == "__main__":
    main()
