"""Translate words to NATO phonetic alphabet."""
import argparse

NATO = {
    'A': 'Alpha', 'B': 'Bravo', 'C': 'Charlie', 'D': 'Delta', 'E': 'Echo',
    'F': 'Foxtrot', 'G': 'Golf', 'H': 'Hotel', 'I': 'India', 'J': 'Juliett',
    'K': 'Kilo', 'L': 'Lima', 'M': 'Mike', 'N': 'November', 'O': 'Oscar',
    'P': 'Papa', 'Q': 'Quebec', 'R': 'Romeo', 'S': 'Sierra', 'T': 'Tango',
    'U': 'Uniform', 'V': 'Victor', 'W': 'Whiskey', 'X': 'X-ray', 'Y': 'Yankee',
    'Z': 'Zulu'
}

def to_nato(word: str) -> list[str]:
    return [NATO.get(c.upper(), c) for c in word if c.isalpha()]

def main():
    parser = argparse.ArgumentParser(description="Spell words in NATO phonetic alphabet.")
    parser.add_argument("word", help="Word to spell")
    args = parser.parse_args()
    print(" ".join(to_nato(args.word)))

if __name__ == "__main__":
    main()
