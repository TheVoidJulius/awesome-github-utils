"""Translate text to and from Morse code."""
import argparse

MORSE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...', '8': '---..',
    '9': '----.', '0': '-----', ' ': '/'
}

def to_morse(text: str) -> str:
    return " ".join(MORSE_DICT.get(c.upper(), "?") for c in text)

def main():
    parser = argparse.ArgumentParser(description="Translate text to Morse code.")
    parser.add_argument("text", help="Text to translate")
    args = parser.parse_args()
    print(to_morse(args.text))

if __name__ == "__main__":
    main()
