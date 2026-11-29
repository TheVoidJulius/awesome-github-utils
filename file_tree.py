"""Display directory hierarchy as an ASCII tree."""
import os
import argparse

def print_tree(dir_path: str, prefix: str = ""):
    entries = sorted(os.listdir(dir_path))
    for i, entry in enumerate(entries):
        path = os.path.join(dir_path, entry)
        is_last = (i == len(entries) - 1)
        connector = "`-- " if is_last else "|-- "
        print(prefix + connector + entry)
        if os.path.isdir(path):
            extension = "    " if is_last else "|   "
            print_tree(path, prefix + extension)

def main():
    parser = argparse.ArgumentParser(description="Print ASCII directory tree.")
    parser.add_argument("dir", nargs="?", default=".", help="Root directory")
    args = parser.parse_args()
    print(args.dir)
    print_tree(args.dir)

if __name__ == "__main__":
    main()
