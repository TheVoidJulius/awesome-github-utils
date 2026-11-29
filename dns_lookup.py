"""Resolve hostnames to IP addresses."""
import socket
import argparse

def resolve(host: str) -> list[str]:
    try:
        _, _, ip_list = socket.gethostbyname_ex(host)
        return ip_list
    except socket.gaierror as e:
        return [f"Resolution error: {e}"]

def main():
    parser = argparse.ArgumentParser(description="Perform DNS hostname lookup.")
    parser.add_argument("hostname", help="Domain or hostname")
    args = parser.parse_args()
    for ip in resolve(args.hostname):
        print(ip)

if __name__ == "__main__":
    main()
