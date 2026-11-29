"""Convert CSV delimiter styles (comma, tab, pipe, semicolon)."""
import csv
import argparse

def convert_delimiter(src: str, in_delim: str, out_delim: str) -> str:
    with open(src, "r", encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=in_delim)
        rows = list(reader)
    from io import StringIO
    out = StringIO()
    writer = csv.writer(out, delimiter=out_delim)
    writer.writerows(rows)
    return out.getvalue()

def main():
    parser = argparse.ArgumentParser(description="Convert CSV delimiters.")
    parser.add_argument("file", help="Input file path")
    parser.add_argument("--from-delim", default=",", help="Current delimiter (default: ',')")
    parser.add_argument("--to-delim", default="	", help="Target delimiter (default: tab)")
    args = parser.parse_args()
    print(convert_delimiter(args.file, args.from_delim, args.to_delim))

if __name__ == "__main__":
    main()
