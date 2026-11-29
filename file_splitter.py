"""Split a large text file into smaller parts by line count."""
import argparse

def split_file(filepath: str, lines_per_chunk: int = 1000):
    with open(filepath, "r", encoding="utf-8") as f:
        chunk_idx = 1
        curr_lines = []
        for line in f:
            curr_lines.append(line)
            if len(curr_lines) >= lines_per_chunk:
                with open(f"{filepath}.part{chunk_idx:03d}", "w", encoding="utf-8") as out:
                    out.writelines(curr_lines)
                chunk_idx += 1
                curr_lines = []
        if curr_lines:
            with open(f"{filepath}.part{chunk_idx:03d}", "w", encoding="utf-8") as out:
                out.writelines(curr_lines)

def main():
    parser = argparse.ArgumentParser(description="Split file into line chunks.")
    parser.add_argument("file", help="File to split")
    parser.add_argument("-n", "--lines", type=int, default=1000, help="Lines per part")
    args = parser.parse_args()
    split_file(args.file, args.lines)
    print("File split completed.")

if __name__ == "__main__":
    main()
