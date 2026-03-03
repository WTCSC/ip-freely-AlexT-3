
"""
Simple Network Scanner

This program:
1. Takes a CIDR network as input (example: 192.168.1.0/24)
2. Calculates all valid host IP addresses
3. Pings each address once
4. Reports whether each host is UP or DOWN

"""

import sys
import ipaddress
import subprocess
import socket


# Ping one IP address
def ping(ip):
    try:
        result = subprocess.run(
            ["ping", "-c", "1", "-W", "1", str(ip)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        return result.returncode == 0
    except:
        return False


# Convert -p input into a list of ports
def get_ports(port_input):
    ports = []

    try:
        if "-" in port_input:
            start, end = port_input.split("-")
            for p in range(int(start), int(end) + 1):
                ports.append(p)

        elif "," in port_input:
            for p in port_input.split(","):
                ports.append(int(p))

        else:
            ports.append(int(port_input))

    except:
        print("Invalid port format.")
        sys.exit(1)

    return ports


# Check if a port is open
def scan_port(ip, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)  # 1 second timeout
        result = s.connect_ex((str(ip), port))
        s.close()
        return result == 0
    except:
        return False


def main():

    # Check arguments
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python ip_freely.py <CIDR>")
        print("  python ip_freely.py -p <ports> <CIDR>")
        sys.exit(1)

    ports = None

    # If using -p
    if sys.argv[1] == "-p":
        if len(sys.argv) != 4:
            print("Usage: python ip_freely.py -p <ports> <CIDR>")
            sys.exit(1)

        ports = get_ports(sys.argv[2])
        cidr = sys.argv[3]

    else:
        if len(sys.argv) != 2:
            print("Usage: python ip_freely.py <CIDR>")
            sys.exit(1)

        cidr = sys.argv[1]

    # Validate CIDR
    try:
        network = ipaddress.ip_network(cidr, strict=False)
    except:
        print("Invalid CIDR notation.")
        sys.exit(1)

    print(f"\nScanning {network}...\n")

    for ip in network.hosts():

        if ping(ip):
            print(f"{ip} (UP)")

            # Only scan ports if -p was used
            if ports:
                for port in ports:
                    if scan_port(ip, port):
                        print(f"   - Port {port} (OPEN)")

        else:
            print(f"{ip} (DOWN)")

    print("\nScan complete.")


if __name__ == "__main__":
    main()