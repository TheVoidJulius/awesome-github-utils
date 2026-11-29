"""Validate commit messages against Conventional Commits rules."""
import re
import argparse

TYPES = {"feat", "fix", "docs", "style", "refactor", "perf", "test", "build", "ci", "chore", "revert"}
CC_REGEX = r"^(" + "|".join(TYPES) + r")(\([a-zA-Z0-9_\-\.]+\))?!?: (.+)$"

def is_valid_commit(msg: str) -> bool:
    first_line = msg.strip().splitlines()[0]
    return bool(re.match(CC_REGEX, first_line))

def main():
    parser = argparse.ArgumentParser(description="Validate commit message against Conventional Commits.")
    parser.add_argument("message", help="Commit message to test")
    args = parser.parse_args()
    valid = is_valid_commit(args.message)
    print(f"Conventional Commit valid: {valid}")

if __name__ == "__main__":
    main()
