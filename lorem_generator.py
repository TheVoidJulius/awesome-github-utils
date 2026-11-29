"""Generate placeholder Lorem Ipsum text."""
import random
import argparse

WORDS = [
    "lorem", "ipsum", "dolor", "sit", "amet", "consectetur", "adipiscing", "elit",
    "sed", "do", "eiusmod", "tempor", "incididunt", "ut", "labore", "et", "dolore",
    "magna", "aliqua", "enim", "ad", "minim", "veniam", "quis", "nostrud"
]

def generate_sentence(min_words=5, max_words=12) -> str:
    count = random.randint(min_words, max_words)
    words = [random.choice(WORDS) for _ in range(count)]
    words[0] = words[0].capitalize()
    return " ".join(words) + "."

def main():
    parser = argparse.ArgumentParser(description="Generate Lorem Ipsum text.")
    parser.add_argument("-n", "--sentences", type=int, default=3, help="Number of sentences")
    args = parser.parse_args()
    print(" ".join(generate_sentence() for _ in range(args.sentences)))

if __name__ == "__main__":
    main()
