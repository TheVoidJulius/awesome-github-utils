"""Normalize MAC addresses to colon, dash, or dot notation."""
import re
import argparse

def format_mac(mac: str, style: str = "colon") -> str:
    cleaned = re.sub(r"[^0-9a-fA-F]", "", mac)
    if len(cleaned) != 12:
        raise ValueError("MAC address must contain exactly 12 hexadecimal characters.")
    if style == "colon":
        return ":".join(cleaned[i:i+2] for i in range(0, 12, 2)).upper()
    if style == "dash":
        return "-".join(cleaned[i:i+2] for i in range(0, 12, 2)).upper()
    if style == "dot":
        return ".".join(cleaned[i:i+4] for i in range(0, 12, 4)).lower()
    return cleaned

def main():
    parser = argparse.ArgumentParser(description="Format MAC addresses.")
    parser.add_argument("mac", help="MAC address")
    parser.add_argument("--style", choices=["colon", "dash", "dot"], default="colon")
    args = parser.parse_args()
    print(format_mac(args.mac, args.style))

if __name__ == "__main__":
    main()
