"""Count vowel and consonant occurrences in text."""
import argparse

VOWELS = set("aeiouAEIOU")

def count_letters(text: str) -> dict:
    vowels = consonants = 0
    for c in text:
        if c.isalpha():
            if c in VOWELS:
                vowels += 1
            else:
                consonants += 1
    return {"vowels": vowels, "consonants": consonants}

def main():
    parser = argparse.ArgumentParser(description="Count vowels and consonants.")
    parser.add_argument("text", help="Input text")
    args = parser.parse_args()
    for k, v in count_letters(args.text).items():
        print(f"{k.capitalize()}: {v}")

if __name__ == "__main__":
    main()
