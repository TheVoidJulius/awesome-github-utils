"""Encode and decode Base32 strings."""
import base64
import argparse

def encode_b32(s: str) -> str:
    return base64.b32encode(s.encode("utf-8")).decode("utf-8")

def decode_b32(s: str) -> str:
    return base64.b32decode(s.encode("utf-8")).decode("utf-8")

def main():
    parser = argparse.ArgumentParser(description="Base32 encoder/decoder.")
    parser.add_argument("action", choices=["encode", "decode"])
    parser.add_argument("text", help="Input string")
    args = parser.parse_args()
    if args.action == "encode":
        print(encode_b32(args.text))
    else:
        print(decode_b32(args.text))

if __name__ == "__main__":
    main()
