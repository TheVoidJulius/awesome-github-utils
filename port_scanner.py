"""Check TCP port accessibility."""
import socket
import argparse

def check_port(host: str, port: int, timeout: float = 2.0) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((host, port)) == 0

def main():
    parser = argparse.ArgumentParser(description="Check TCP port status.")
    parser.add_argument("host", help="Hostname or IP")
    parser.add_argument("port", type=int, help="Port number")
    args = parser.parse_args()
    open_state = check_port(args.host, args.port)
    print(f"{args.host}:{args.port} is {'OPEN' if open_state else 'CLOSED'}")

if __name__ == "__main__":
    main()
