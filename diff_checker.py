"""Generate unified diff comparison between two text files."""
import difflib
import argparse

def diff_files(f1: str, f2: str) -> list[str]:
    lines1 = open(f1, "r", encoding="utf-8").readlines()
    lines2 = open(f2, "r", encoding="utf-8").readlines()
    return list(difflib.unified_diff(lines1, lines2, fromfile=f1, tofile=f2))

def main():
    parser = argparse.ArgumentParser(description="Compare two text files.")
    parser.add_argument("file1", help="First file")
    parser.add_argument("file2", help="Second file")
    args = parser.parse_args()
    for line in diff_files(args.file1, args.file2):
        print(line, end="")

if __name__ == "__main__":
    main()
