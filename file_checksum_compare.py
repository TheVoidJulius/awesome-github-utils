"""Compare if two files are byte-for-byte identical via SHA256."""
import hashlib
import argparse

def hash_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    parser = argparse.ArgumentParser(description="Check if two files are identical.")
    parser.add_argument("file1", help="First file")
    parser.add_argument("file2", help="Second file")
    args = parser.parse_args()
    same = hash_file(args.file1) == hash_file(args.file2)
    print(f"Files are identical: {same}")

if __name__ == "__main__":
    main()
