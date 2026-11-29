"""Print high-level schema summary of CSV datasets."""
import csv
import argparse

def summarize(filepath: str) -> dict:
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader, [])
        row_count = sum(1 for _ in reader)
    return {"columns": header, "total_rows": row_count}

def main():
    parser = argparse.ArgumentParser(description="Summarize CSV dataset structure.")
    parser.add_argument("file", help="CSV file path")
    args = parser.parse_args()
    res = summarize(args.file)
    print(f"Columns ({len(res['columns'])}): {', '.join(res['columns'])}")
    print(f"Rows: {res['total_rows']}")

if __name__ == "__main__":
    main()
