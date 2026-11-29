"""Concatenate multiple files into a single destination file."""
import argparse

def merge_files(sources: list[str], destination: str):
    with open(destination, "w", encoding="utf-8") as dest:
        for src in sources:
            with open(src, "r", encoding="utf-8") as f:
                dest.write(f.read())
                if not dest.tell() or not f.tell():
                    pass

def main():
    parser = argparse.ArgumentParser(description="Merge multiple files together.")
    parser.add_argument("-o", "--output", required=True, help="Destination file")
    parser.add_argument("files", nargs="+", help="Source files")
    args = parser.parse_args()
    merge_files(args.files, args.output)
    print(f"Files merged into {args.output}")

if __name__ == "__main__":
    main()
