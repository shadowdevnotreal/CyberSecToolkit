#!/usr/bin/env python3
"""
CyberSecToolKit - Safe Target Testing
Tests connectivity and basic scanning against authorized safe testing targets
"""

import sys
import requests
import socket
import subprocess
from pathlib import Path

# Safe, publicly authorized testing targets
SAFE_TARGETS = {
    'testphp.vulnweb.com': {
        'name': 'Acunetix Test Site',
        'description': 'Intentionally vulnerable PHP application for testing',
        'authorized': True,
        'protocols': ['http']
    },
    'demo.testfire.net': {
        'name': 'Altoro Mutual Demo',
        'description': 'Intentionally vulnerable banking application',
        'authorized': True,
        'protocols': ['http']
    },
    'scanme.nmap.org': {
        'name': 'Nmap Scan Test',
        'description': 'Authorized target for nmap scanning practice',
        'authorized': True,
        'protocols': ['http']
    },
    'zero.webappsecurity.com': {
        'name': 'Zero Bank',
        'description': 'Intentionally vulnerable web application',
        'authorized': True,
        'protocols': ['http']
    },
}

def test_http_connectivity(target):
    """Test HTTP connectivity to target"""
    print(f"  [*] Testing HTTP connectivity to {target}...")
    try:
        response = requests.get(f"http://{target}", timeout=10, allow_redirects=True)
        print(f"  [✓] HTTP {response.status_code} - Target is reachable")
        return True, response.status_code
    except requests.exceptions.Timeout:
        print(f"  [!] Connection timed out")
        return False, "timeout"
    except requests.exceptions.ConnectionError:
        print(f"  [!] Connection failed")
        return False, "connection_error"
    except Exception as e:
        print(f"  [!] Error: {str(e)}")
        return False, str(e)

def test_dns_resolution(target):
    """Test DNS resolution"""
    print(f"  [*] Testing DNS resolution for {target}...")
    try:
        ip = socket.gethostbyname(target)
        print(f"  [✓] Resolved to: {ip}")
        return True, ip
    except socket.gaierror:
        print(f"  [✗] DNS resolution failed")
        return False, None

def test_port_open(target, port):
    """Test if a specific port is open"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        result = sock.connect_ex((target, port))
        sock.close()
        if result == 0:
            print(f"  [✓] Port {port}/tcp is open")
            return True
        else:
            print(f"  [!] Port {port}/tcp is closed or filtered")
            return False
    except Exception as e:
        print(f"  [!] Error testing port {port}: {str(e)}")
        return False

def run_quick_nmap_scan(target):
    """Run a quick nmap scan if nmap is available"""
    print(f"  [*] Attempting quick nmap scan...")
    try:
        result = subprocess.run(
            ['nmap', '-sV', '-T4', '--top-ports', '10', target],
            capture_output=True,
            text=True,
            timeout=60
        )

        if result.returncode == 0:
            print(f"  [✓] Nmap scan completed successfully")
            print("\n" + "  " + "\n  ".join(result.stdout.split('\n')[:15]))  # First 15 lines
            return True
        else:
            print(f"  [!] Nmap scan failed: {result.stderr}")
            return False

    except FileNotFoundError:
        print(f"  [!] Nmap not installed (install with: apt-get install nmap)")
        return False
    except subprocess.TimeoutExpired:
        print(f"  [!] Nmap scan timed out")
        return False
    except Exception as e:
        print(f"  [!] Error running nmap: {str(e)}")
        return False

def test_target(target_domain, target_info):
    """Comprehensive test of a safe target"""
    print("\n" + "=" * 80)
    print(f"Testing: {target_info['name']} ({target_domain})")
    print(f"Description: {target_info['description']}")
    print("=" * 80)

    results = {
        'dns': False,
        'http': False,
        'ports': {},
        'nmap': False
    }

    # DNS Resolution
    dns_ok, ip = test_dns_resolution(target_domain)
    results['dns'] = dns_ok

    if not dns_ok:
        print("\n[✗] Target not reachable - skipping further tests")
        return results

    print()

    # HTTP Connectivity
    http_ok, status = test_http_connectivity(target_domain)
    results['http'] = http_ok

    print()

    # Common ports
    common_ports = [80, 443, 8080]
    for port in common_ports:
        port_ok = test_port_open(target_domain, port)
        results['ports'][port] = port_ok

    print()

    # Nmap scan (if available)
    nmap_ok = run_quick_nmap_scan(target_domain)
    results['nmap'] = nmap_ok

    return results

def main():
    """Test all safe targets"""
    print("=" * 80)
    print("  CyberSecToolKit - Safe Target Testing")
    print("  Testing connectivity to authorized practice targets")
    print("=" * 80)
    print()
    print("LEGAL NOTE: All targets listed are publicly authorized for security testing")
    print()

    all_results = {}

    for target_domain, target_info in SAFE_TARGETS.items():
        results = test_target(target_domain, target_info)
        all_results[target_domain] = results

    # Summary
    print("\n" + "=" * 80)
    print("  SUMMARY")
    print("=" * 80)
    print()

    reachable_count = sum(1 for r in all_results.values() if r['dns'] and r['http'])
    total_count = len(all_results)

    print(f"Reachable Targets: {reachable_count}/{total_count}")
    print()

    for target, results in all_results.items():
        status = "✓ REACHABLE" if (results['dns'] and results['http']) else "✗ UNREACHABLE"
        print(f"  {target:30s} - {status}")

    print()
    print("[*] These targets can be added to config.yaml for authorized testing")
    print("[*] Run setup wizard: python3 scripts/setup_wizard.py")
    print()

    return 0

if __name__ == '__main__':
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n[!] Testing cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n[✗] Testing failed: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
