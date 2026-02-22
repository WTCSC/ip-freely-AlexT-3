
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


# Function to ping a single IP address
def ping(ip):
    """
    Sends 1 ping packet to the given IP address.
    Returns True if host responds, False otherwise.
    """

    # -c 1 means send 1 packet (Mac/Linux)
    result = subprocess.run(
        ["ping", "-c", "1", str(ip)],
        stdout=subprocess.DEVNULL  # hide ping output
    )

    # If return code is 0, the host responded
    return result.returncode == 0


# Main Program
def main():

    # Make sure user provided a CIDR argument
    if len(sys.argv) != 2:
        print("Usage: python ip_freely.py <CIDR>")
        print("Example: python ip_freely.py 192.168.1.0/24")
        sys.exit(1)

    cidr = sys.argv[1]

    try:
        # Convert CIDR into a network object
        network = ipaddress.ip_network(cidr, strict=False)
    except ValueError:
        print("Invalid CIDR notation.")
        sys.exit(1)

    print(f"\nScanning network {network}...\n")

    up_count = 0
    down_count = 0

    # Loop through all valid host IP addresses
    # (This automatically skips network and broadcast addresses)
    for ip in network.hosts():

        if ping(ip):
            print(f"{ip}  -  UP")
            up_count += 1
        else:
            print(f"{ip}  -  DOWN")
            down_count += 1

    print("\nScan complete.")
    print(f"Active hosts: {up_count}")
    print(f"Down hosts:   {down_count}")


# Run the program
if __name__ == "__main__":
    main()