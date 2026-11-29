"""Validate and categorize IP addresses."""
import ipaddress
import argparse

def inspect_ip(ip_str: str) -> dict:
    try:
        ip = ipaddress.ip_address(ip_str.strip())
        return {
            "valid": True,
            "version": ip.version,
            "is_private": ip.is_private,
            "is_loopback": ip.is_loopback,
        }
    except ValueError:
        return {"valid": False}

def main():
    parser = argparse.ArgumentParser(description="Validate IP addresses.")
    parser.add_argument("ip", help="IP address string")
    args = parser.parse_args()
    res = inspect_ip(args.ip)
    for k, v in res.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()
