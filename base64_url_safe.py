"""URL-safe Base64 encoder and decoder without padding."""
import base64
import argparse

def encode_url_b64(text: str) -> str:
    return base64.urlsafe_b64encode(text.encode("utf-8")).decode("utf-8").rstrip("=")

def decode_url_b64(b64_str: str) -> str:
    padded = b64_str + "=" * ((4 - len(b64_str) % 4) % 4)
    return base64.urlsafe_b64decode(padded).decode("utf-8")

def main():
    parser = argparse.ArgumentParser(description="URL-safe Base64 encode/decode.")
    parser.add_argument("action", choices=["encode", "decode"])
    parser.add_argument("text", help="Text to convert")
    args = parser.parse_args()
    if args.action == "encode":
        print(encode_url_b64(args.text))
    else:
        print(decode_url_b64(args.text))

if __name__ == "__main__":
    main()
