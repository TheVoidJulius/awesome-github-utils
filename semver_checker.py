"""Parse and compare Semantic Version (SemVer) tuples."""
import re
import argparse

SEMVER_RE = r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"

def parse_semver(v: str) -> tuple[int, int, int]:
    m = re.match(SEMVER_RE, v.strip().lstrip("v"))
    if not m:
        raise ValueError(f"Invalid semver: {v}")
    return tuple(map(int, m.groups()))

def main():
    parser = argparse.ArgumentParser(description="Compare two semantic versions.")
    parser.add_argument("v1", help="First version")
    parser.add_argument("v2", help="Second version")
    args = parser.parse_args()
    t1 = parse_semver(args.v1)
    t2 = parse_semver(args.v2)
    cmp = (t1 > t2) - (t1 < t2)
    symbols = {-1: "<", 0: "==", 1: ">"}
    print(f"{args.v1} {symbols[cmp]} {args.v2}")

if __name__ == "__main__":
    main()
