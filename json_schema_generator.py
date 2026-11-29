"""Infer draft JSON schema from sample JSON objects."""
import json
import argparse

def infer_type(val):
    if isinstance(val, dict): return "object"
    if isinstance(val, list): return "array"
    if isinstance(val, str): return "string"
    if isinstance(val, bool): return "boolean"
    if isinstance(val, (int, float)): return "number"
    return "null"

def infer_schema(obj):
    if isinstance(obj, dict):
        return {
            "type": "object",
            "properties": {k: infer_schema(v) for k, v in obj.items()}
        }
    return {"type": infer_type(obj)}

def main():
    parser = argparse.ArgumentParser(description="Generate basic JSON schema.")
    parser.add_argument("file", help="Sample JSON file")
    args = parser.parse_args()
    data = json.load(open(args.file))
    print(json.dumps(infer_schema(data), indent=2))

if __name__ == "__main__":
    main()
