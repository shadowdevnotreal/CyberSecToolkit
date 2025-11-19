#!/usr/bin/env python3
"""
Reconnaissance Testing Module
Offensive cybersecurity tool for network discovery
REQUIRES AUTHORIZATION - All operations are logged
"""
import subprocess
import sys
import os
import json
from datetime import datetime

# Import centralized authorization service
sys.path.insert(0, os.path.dirname(__file__))
from authorization_service import require_authorization, get_auth_service

@require_authorization('reconnaissance')
def run_nmap_scan(target_ip, scan_type='quick', user='system'):
    """Runs an Nmap scan based on the specified scan type.
    Authorization is checked via decorator - all attempts are logged."""

    scans = {
        'quick': ['nmap', '-F', target_ip],
        'aggressive': ['nmap', '-A', target_ip],
        'full': ['nmap', '-p-', target_ip]
    }

    if scan_type not in scans:
        print("[-] Invalid scan type. Choose from: quick, aggressive, full")
        return None

    print(f"[+] Running {scan_type} scan on {target_ip}...")
    try:
        result = subprocess.run(scans[scan_type], capture_output=True, text=True, check=True, timeout=300)
        print("[+] Scan completed successfully.")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"[-] Nmap scan failed: {e}")
        return None
    except FileNotFoundError:
        print("[-] nmap not found. Using basic connectivity check instead.")
        return basic_connectivity_check(target_ip)
    except subprocess.TimeoutExpired:
        print("[-] Scan timed out after 5 minutes")
        return None

def basic_connectivity_check(target_ip):
    """Basic connectivity check when nmap is not available."""
    print(f"[+] Running basic connectivity check on {target_ip}...")
    try:
        result = subprocess.run(['ping', '-c', '4', target_ip], capture_output=True, text=True, timeout=10)
        return f"Basic connectivity check:\n{result.stdout}"
    except Exception as e:
        return f"Connectivity check failed: {e}"

def save_results(output, scan_type, target_ip):
    """Saves the scan results to a log file."""
    log_dir = "./logs"
    os.makedirs(log_dir, exist_ok=True)

    log_file = f"{log_dir}/reconnaissance_results.log"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(log_file, "a") as file:
        file.write(f"\n{'='*70}\n")
        file.write(f"=== {scan_type.upper()} SCAN ===\n")
        file.write(f"Timestamp: {timestamp}\n")
        file.write(f"Target: {target_ip}\n")
        file.write(f"{'='*70}\n")
        file.write(output)
        file.write("\n\n")

    print(f"[+] Scan results saved to {log_file}")

    # Also save as JSON
    json_file = f"{log_dir}/reconnaissance_{int(datetime.now().timestamp())}.json"
    json_data = {
        "timestamp": timestamp,
        "target": target_ip,
        "scan_type": scan_type,
        "results": output
    }
    with open(json_file, "w") as jf:
        json.dump(json_data, jf, indent=2)

def main():
    # Display authorization header
    auth_service = get_auth_service()
    print("\n" + "="*70)
    print("  CyberSecToolKit - Reconnaissance Module")
    print("  OFFENSIVE TOOL - Authorization Required")
    print("="*70)
    print(f"Authorization Enforcement: {'ENABLED' if auth_service.authorization_required else 'DISABLED'}")
    print(f"Authorized Targets: {len(auth_service.allowed_targets)} configured")
    print(f"Audit Logging: ENABLED")
    print("="*70 + "\n")

    if len(sys.argv) < 2:
        print("Usage: python3 reconnaissance_tests.py <target_ip> [scan_type]")
        print("Scan types: quick (default), aggressive, full")
        target_ip = input("Enter the target IP for reconnaissance: ")
        scan_type = input("Enter scan type [quick/aggressive/full] (default: quick): ").strip() or 'quick'
    else:
        target_ip = sys.argv[1]
        scan_type = sys.argv[2] if len(sys.argv) > 2 else 'quick'

    user = os.getenv('USER', 'system')
    output = run_nmap_scan(target_ip, scan_type, user=user)
    if output:
        save_results(output, scan_type, target_ip)
        print("[+] Reconnaissance test completed successfully")
        print(f"[+] Authorization log: {auth_service.audit_log}")
    else:
        print("[-] Reconnaissance test failed or unauthorized")
        sys.exit(1)

if __name__ == "__main__":
    main()
