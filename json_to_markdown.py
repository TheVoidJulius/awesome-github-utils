"""Convert list of JSON objects to a Markdown table."""
import json
import argparse

def json_to_md_table(filepath: str) -> str:
    data = json.load(open(filepath))
    if not isinstance(data, list) or not data:
        return "Input must be a non-empty JSON list of dictionaries."
    headers = list(data[0].keys())
    out = ["| " + " | ".join(headers) + " |"]
    out.append("| " + " | ".join(["---"] * len(headers)) + " |")
    for row in data:
        out.append("| " + " | ".join(str(row.get(h, "")) for h in headers) + " |")
    return "
".join(out)

def main():
    parser = argparse.ArgumentParser(description="Convert JSON list to Markdown table.")
    parser.add_argument("file", help="JSON file")
    args = parser.parse_args()
    print(json_to_md_table(args.file))

if __name__ == "__main__":
    main()
