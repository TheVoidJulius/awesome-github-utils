"""Generate random hex color codes."""
import secrets
import argparse

def get_random_hex() -> str:
    return f"#{secrets.token_hex(3)}"

def main():
    parser = argparse.ArgumentParser(description="Generate random hex colors.")
    parser.add_argument("-n", "--count", type=int, default=1, help="Count")
    args = parser.parse_args()
    for _ in range(args.count):
        print(get_random_hex())

if __name__ == "__main__":
    main()
