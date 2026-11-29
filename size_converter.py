"""Format raw bytes into human readable binary/decimal units."""
import argparse

def format_bytes(size: float, decimal: bool = False) -> str:
    base = 1000 if decimal else 1024
    units = ["B", "KB", "MB", "GB", "TB", "PB"] if decimal else ["B", "KiB", "MiB", "GiB", "TiB", "PiB"]
    for unit in units:
        if size < base:
            return f"{size:.2f} {unit}"
        size /= base
    return f"{size:.2f} PB"

def main():
    parser = argparse.ArgumentParser(description="Format byte values into readable units.")
    parser.add_argument("bytes", type=float, help="Size in bytes")
    parser.add_argument("--decimal", action="store_true", help="Use base 1000 units instead of 1024")
    args = parser.parse_args()
    print(format_bytes(args.bytes, args.decimal))

if __name__ == "__main__":
    main()
