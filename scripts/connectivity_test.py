#!/usr/bin/env python3
"""
CyberSecToolKit - Connectivity Testing
Simple network connectivity checker with port scanning
"""

import subprocess
import sys
import os
import socket

# Whitelisted targets for educational use
ALLOWED_TARGETS = [
    "192.168.56.101",
    "192.168.56.102",
    "10.0.0.100",
    "localhost",
    "127.0.0.1"
]

def is_target_allowed(target_ip):
    """Check if target is in whitelist"""
    return target_ip in ALLOWED_TARGETS

def ping_host(target_ip):
    """
    Pings the target IP to check connectivity.
    """
    print(f"[+] Pinging {target_ip}...")
    try:
        # Use -c for Linux/Mac, -n for Windows
        param = '-n' if sys.platform.startswith('win') else '-c'
        subprocess.run(['ping', param, '4', target_ip],
                      check=True,
                      stdout=subprocess.PIPE,
                      stderr=subprocess.PIPE)
        print(f"[+] {target_ip} is reachable")
        return True
    except subprocess.CalledProcessError:
        print(f"[-] Ping to {target_ip} failed.")
        return False
    except FileNotFoundError:
        print("[-] Ping command not found. Skipping ping test.")
        return None

def check_port(target_ip, port):
    """
    Checks if a specific port is open on the target IP.
    """
    print(f"[+] Checking port {port} on {target_ip}...")
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)
        result = sock.connect_ex((target_ip, port))
        sock.close()
        if result == 0:
            print(f"[+] Port {port} is OPEN")
            return True
        else:
            print(f"[-] Port {port} is CLOSED")
            return False
    except socket.gaierror:
        print(f"[-] Could not resolve {target_ip}")
        return False
    except Exception as e:
        print(f"[-] Error checking port {port}: {e}")
        return False

def save_connectivity_results(target_ip, ping_status, port_status):
    """
    Saves the connectivity test results to a log file.
    """
    log_file = "./logs/connectivity_results.log"
    os.makedirs(os.path.dirname(log_file), exist_ok=True)

    with open(log_file, "a") as file:
        file.write("=" * 50 + "\n")
        file.write("=== Connectivity Test ===\n")
        file.write(f"Target: {target_ip}\n")
        file.write(f"Timestamp: {subprocess.check_output(['date']).decode().strip()}\n")
        file.write(f"Ping Status: {'Success' if ping_status else 'Failed' if ping_status is False else 'N/A'}\n")
        file.write("\nPort Scan Results:\n")
        for port, status in port_status.items():
            file.write(f"  Port {port}: {'OPEN' if status else 'CLOSED'}\n")
        file.write("=" * 50 + "\n\n")

    print(f"[+] Connectivity results saved to {log_file}")

def main():
    print("=" * 60)
    print("  CyberSecToolKit - Connectivity Testing")
    print("  Educational Use Only")
    print("=" * 60)
    print()

    # Get target IP
    if len(sys.argv) > 1:
        target_ip = sys.argv[1]
    else:
        print("Whitelisted targets:")
        for target in ALLOWED_TARGETS:
            print(f"  - {target}")
        print()
        target_ip = input("Enter the target IP for connectivity test: ").strip()

    # Validate target
    if not is_target_allowed(target_ip):
        print(f"\n[!] ERROR: Target {target_ip} is not in the whitelist!")
        print("[!] For educational use, only whitelisted targets are allowed.")
        print("\nWhitelisted targets:")
        for target in ALLOWED_TARGETS:
            print(f"  - {target}")
        return 1

    print(f"\n[*] Starting connectivity test for {target_ip}")
    print()

    # Perform ping test
    ping_status = ping_host(target_ip)

    # Common ports to check
    ports_to_check = [22, 80, 443, 3306, 5432, 8080]
    print(f"\n[*] Checking common ports...")
    port_status = {}

    for port in ports_to_check:
        port_status[port] = check_port(target_ip, port)

    # Save results
    print()
    save_connectivity_results(target_ip, ping_status, port_status)

    # Summary
    print("\n" + "=" * 60)
    print("  Test Summary")
    print("=" * 60)
    print(f"Target: {target_ip}")
    print(f"Ping: {'✓ Success' if ping_status else '✗ Failed' if ping_status is False else '- N/A'}")
    open_ports = [port for port, status in port_status.items() if status]
    print(f"Open Ports: {', '.join(map(str, open_ports)) if open_ports else 'None'}")
    print("=" * 60)

    return 0

if __name__ == "__main__":
    sys.exit(main())
