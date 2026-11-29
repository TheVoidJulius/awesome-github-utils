"""Convert strings between different naming conventions."""
import re
import argparse

def split_words(s: str) -> list[str]:
    return re.sub(r"([A-Z]+)", r" ", s).replace("_", " ").replace("-", " ").split()

def to_snake(s: str) -> str:
    return "_".join(w.lower() for w in split_words(s))

def to_kebab(s: str) -> str:
    return "-".join(w.lower() for w in split_words(s))

def to_camel(s: str) -> str:
    words = [w.lower() for w in split_words(s)]
    return words[0] + "".join(w.capitalize() for w in words[1:]) if words else ""

def to_pascal(s: str) -> str:
    return "".join(w.capitalize() for w in split_words(s))

def main():
    parser = argparse.ArgumentParser(description="Convert string case styles.")
    parser.add_argument("text", help="Input text")
    parser.add_argument("--to", choices=["snake", "kebab", "camel", "pascal"], default="snake")
    args = parser.parse_args()
    funcs = {"snake": to_snake, "kebab": to_kebab, "camel": to_camel, "pascal": to_pascal}
    print(funcs[args.to](args.text))

if __name__ == "__main__":
    main()
