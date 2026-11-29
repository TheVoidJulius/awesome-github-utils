"""Filter CSV files to only include selected columns."""
import csv
import sys
import argparse

def filter_csv(filepath: str, columns: list[str]):
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        writer = csv.DictWriter(sys.stdout, fieldnames=columns)
        writer.writeheader()
        for row in reader:
            filtered = {col: row.get(col, "") for col in columns}
            writer.writerow(filtered)

def main():
    parser = argparse.ArgumentParser(description="Extract selected columns from CSV.")
    parser.add_argument("file", help="CSV file path")
    parser.add_argument("columns", nargs="+", help="Columns to keep")
    args = parser.parse_args()
    filter_csv(args.file, args.columns)

if __name__ == "__main__":
    main()
