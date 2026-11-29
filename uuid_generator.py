"""Generate random UUIDv4 identifiers."""
import uuid
import argparse

def generate_uuids(count: int = 1) -> list[str]:
    return [str(uuid.uuid4()) for _ in range(count)]

def main():
    parser = argparse.ArgumentParser(description="Generate UUIDv4 identifiers.")
    parser.add_argument("-n", "--count", type=int, default=1, help="Number of UUIDs to generate")
    args = parser.parse_args()
    for u in generate_uuids(args.count):
        print(u)

if __name__ == "__main__":
    main()
