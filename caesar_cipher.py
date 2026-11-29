"""Caesar cipher implementation with custom shift."""
import argparse

def caesar_cipher(text: str, shift: int) -> str:
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)

def main():
    parser = argparse.ArgumentParser(description="Caesar cipher tool.")
    parser.add_argument("text", help="Text to transform")
    parser.add_argument("-s", "--shift", type=int, default=3, help="Shift step (default: 3)")
    args = parser.parse_args()
    print(caesar_cipher(args.text, args.shift))

if __name__ == "__main__":
    main()
