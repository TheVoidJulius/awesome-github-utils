"""Split a list or stream of items into N-sized batches."""
import sys
import argparse

def chunk_items(items: list, size: int):
    for i in range(0, len(items), size):
        yield items[i:i + size]

def main():
    parser = argparse.ArgumentParser(description="Chunk items into batches.")
    parser.add_argument("-s", "--size", type=int, default=5, help="Batch size")
    args = parser.parse_args()
    lines = [line.strip() for line in sys.stdin if line.strip()]
    for batch in chunk_items(lines, args.size):
        print(", ".join(batch))

if __name__ == "__main__":
    main()
