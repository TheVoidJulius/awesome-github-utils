"""Count code, blank, and comment lines in Python files."""
import argparse

def analyze_file(path: str) -> dict:
    code = blanks = comments = 0
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            stripped = line.strip()
            if not stripped:
                blanks += 1
            elif stripped.startswith("#"):
                comments += 1
            else:
                code += 1
    return {"code": code, "comments": comments, "blanks": blanks, "total": code + comments + blanks}

def main():
    parser = argparse.ArgumentParser(description="Analyze source lines.")
    parser.add_argument("file", help="Python file path")
    args = parser.parse_args()
    res = analyze_file(args.file)
    for k, v in res.items():
        print(f"{k.capitalize()}: {v}")

if __name__ == "__main__":
    main()
