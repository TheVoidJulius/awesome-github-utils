"""Inspect JWT tokens without signature verification."""
import json
import base64
import argparse

def decode_segment(seg: str) -> dict:
    padded = seg + "=" * ((4 - len(seg) % 4) % 4)
    return json.loads(base64.urlsafe_b64decode(padded.encode()).decode())

def inspect_jwt(token: str) -> tuple[dict, dict]:
    parts = token.strip().split(".")
    if len(parts) != 3:
        raise ValueError("Invalid JWT format, expected 3 segments.")
    header = decode_segment(parts[0])
    payload = decode_segment(parts[1])
    return header, payload

def main():
    parser = argparse.ArgumentParser(description="Decode JWT header and payload.")
    parser.add_argument("token", help="JWT token string")
    args = parser.parse_args()
    header, payload = inspect_jwt(args.token)
    print("=== HEADER ===")
    print(json.dumps(header, indent=2))
    print("=== PAYLOAD ===")
    print(json.dumps(payload, indent=2))

if __name__ == "__main__":
    main()
