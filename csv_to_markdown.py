"""Convert CSV files into GitHub Flavored Markdown tables."""
import csv
import sys
import argparse

def to_markdown_table(filepath: str) -> str:
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        rows = list(reader)
    if not rows:
        return ""
    header = rows[0]
    out = ["| " + " | ".join(header) + " |"]
    out.append("| " + " | ".join(["---"] * len(header)) + " |")
    for row in rows[1:]:
        out.append("| " + " | ".join(row) + " |")
    return "
".join(out)

def main():
    parser = argparse.ArgumentParser(description="Convert CSV to Markdown table.")
    parser.add_argument("file", help="CSV file")
    args = parser.parse_args()
    print(to_markdown_table(args.file))

if __name__ == "__main__":
    main()
