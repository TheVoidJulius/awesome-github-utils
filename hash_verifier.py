"""Verify file integrity against an expected hex checksum."""
import hashlib
import argparse

def verify(filepath: str, expected_hash: str, algo: str = "sha256") -> bool:
    h = hashlib.new(algo)
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest().lower() == expected_hash.strip().lower()

def main():
    parser = argparse.ArgumentParser(description="Verify file checksum.")
    parser.add_argument("file", help="Path to file")
    parser.add_argument("expected", help="Expected checksum string")
    parser.add_argument("--algo", default="sha256", choices=["md5", "sha1", "sha256", "sha512"])
    args = parser.parse_args()
    valid = verify(args.file, args.expected, args.algo)
    print(f"Integrity check: {'MATCH' if valid else 'MISMATCH'}")

if __name__ == "__main__":
    main()
