"""Calculate network details for IPv4 CIDR blocks."""
import ipaddress
import argparse

def calculate_cidr(cidr: str) -> dict:
    net = ipaddress.ip_network(cidr, strict=False)
    return {
        "network_address": str(net.network_address),
        "netmask": str(net.netmask),
        "broadcast_address": str(net.broadcast_address),
        "total_hosts": net.num_addresses,
        "usable_hosts": max(0, net.num_addresses - 2) if net.prefixlen < 31 else net.num_addresses
    }

def main():
    parser = argparse.ArgumentParser(description="Calculate CIDR network properties.")
    parser.add_argument("cidr", help="CIDR block (e.g. 192.168.1.0/24)")
    args = parser.parse_args()
    for k, v in calculate_cidr(args.cidr).items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()
