#!/usr/bin/env python3
"""
CyberSecToolKit - Network Packet Analyzer
Educational packet capture and analysis tool for authorized security testing

AUTHORIZED USE ONLY - Requires explicit written authorization
Network traffic analysis for penetration testing and security audits
"""

import sys
import os
import json
import time
from datetime import datetime
from collections import Counter

# Add scripts to path
sys.path.insert(0, os.path.dirname(__file__))
from logging_utils import setup_logger
from authorization_service import get_auth_service
from config import config

# Setup logging
logger = setup_logger(__name__, 'packet_analyzer.log')

# Try to import scapy (optional)
try:
    from scapy.all import sniff, IP, TCP, UDP, ICMP, ARP
    HAS_SCAPY = True
    logger.info("Scapy library available for packet capture")
except ImportError:
    HAS_SCAPY = False
    logger.warning("Scapy library not installed - using simulation mode")
    logger.warning("Install with: pip install scapy")

def analyze_packet_summary(packet_count=100):
    """
    Capture and analyze network packets.

    Educational demonstration of packet capture and analysis.
    Requires root/admin privileges for actual packet capture.

    Args:
        packet_count: Number of packets to capture

    Returns:
        dict: Analysis results with protocol distribution and statistics
    """
    logger.info(f"Starting packet capture ({packet_count} packets)")

    if not HAS_SCAPY:
        logger.info("Running in simulation mode")
        return simulate_packet_capture(packet_count)

    try:
        logger.info("Capturing network traffic...")
        logger.warning("This requires root/administrator privileges")

        packets = []
        protocols = Counter()
        src_ips = Counter()
        dst_ips = Counter()
        ports = Counter()

        def packet_handler(pkt):
            packets.append(pkt)

            if IP in pkt:
                src_ips[pkt[IP].src] += 1
                dst_ips[pkt[IP].dst] += 1

                if TCP in pkt:
                    protocols['TCP'] += 1
                    ports[pkt[TCP].dport] += 1
                elif UDP in pkt:
                    protocols['UDP'] += 1
                    ports[pkt[UDP].dport] += 1
                elif ICMP in pkt:
                    protocols['ICMP'] += 1

            elif ARP in pkt:
                protocols['ARP'] += 1

        # Capture packets
        sniff(prn=packet_handler, count=packet_count, timeout=30)

        logger.info(f"Captured {len(packets)} packets")

        results = {
            'total_packets': len(packets),
            'protocols': dict(protocols.most_common()),
            'top_sources': dict(src_ips.most_common(5)),
            'top_destinations': dict(dst_ips.most_common(5)),
            'top_ports': dict(ports.most_common(10)),
            'timestamp': datetime.now().isoformat()
        }

        return results

    except PermissionError:
        logger.error("Permission denied - packet capture requires root/admin privileges")
        logger.info("Try running with: sudo python3 packet_analyzer.py")
        return simulate_packet_capture(packet_count)

    except Exception as e:
        logger.error(f"Packet capture error: {e}")
        return simulate_packet_capture(packet_count)

def simulate_packet_capture(packet_count=100):
    """
    Simulate packet capture for demonstration purposes.

    Generates realistic-looking packet statistics without actual capture.

    Args:
        packet_count: Simulated packet count

    Returns:
        dict: Simulated analysis results
    """
    logger.info("Generating simulated packet capture data")

    results = {
        'total_packets': packet_count,
        'mode': 'simulation',
        'protocols': {
            'TCP': int(packet_count * 0.65),
            'UDP': int(packet_count * 0.20),
            'ICMP': int(packet_count * 0.10),
            'ARP': int(packet_count * 0.05)
        },
        'top_sources': {
            '192.168.1.100': 35,
            '192.168.1.1': 28,
            '192.168.1.105': 15,
            '10.0.0.50': 12,
            '172.16.0.10': 10
        },
        'top_destinations': {
            '8.8.8.8': 25,
            '1.1.1.1': 20,
            '192.168.1.1': 18,
            '172.217.14.206': 15,
            '151.101.1.69': 12
        },
        'top_ports': {
            443: 45,  # HTTPS
            80: 25,   # HTTP
            53: 15,   # DNS
            22: 8,    # SSH
            3389: 5,  # RDP
            21: 2     # FTP
        },
        'timestamp': datetime.now().isoformat()
    }

    logger.info("Simulation complete")
    return results

def analyze_protocol_distribution(results):
    """
    Analyze protocol distribution from packet capture results.

    Args:
        results: Packet capture results dictionary

    Returns:
        dict: Protocol analysis with percentages
    """
    total = results['total_packets']
    protocols = results.get('protocols', {})

    analysis = {
        'total_packets': total,
        'protocol_breakdown': {}
    }

    for protocol, count in protocols.items():
        percentage = (count / total) * 100
        analysis['protocol_breakdown'][protocol] = {
            'count': count,
            'percentage': round(percentage, 2)
        }

    return analysis

def identify_suspicious_traffic(results):
    """
    Identify potentially suspicious network traffic patterns.

    Educational demonstration of security monitoring.

    Args:
        results: Packet capture results

    Returns:
        list: List of potential security concerns
    """
    logger.info("Analyzing for suspicious patterns")

    concerns = []
    ports = results.get('top_ports', {})

    # Check for unusual port activity
    suspicious_ports = {
        21: 'FTP (unencrypted file transfer)',
        23: 'Telnet (unencrypted remote access)',
        3389: 'RDP (Remote Desktop - common attack target)',
        445: 'SMB (file sharing - ransomware vector)',
        1433: 'MSSQL (database - should be internal only)',
        3306: 'MySQL (database - should be internal only)'
    }

    for port, description in suspicious_ports.items():
        if port in ports:
            concerns.append({
                'type': 'Suspicious Port',
                'port': port,
                'description': description,
                'count': ports[port],
                'severity': 'MEDIUM'
            })

    # Check for excessive ICMP (potential ping sweep/DoS)
    protocols = results.get('protocols', {})
    if protocols.get('ICMP', 0) > results['total_packets'] * 0.3:
        concerns.append({
            'type': 'Excessive ICMP',
            'description': 'High ICMP traffic may indicate ping sweep or DoS',
            'percentage': round((protocols['ICMP'] / results['total_packets']) * 100, 2),
            'severity': 'HIGH'
        })

    if not concerns:
        logger.info("No obvious suspicious patterns detected")
    else:
        logger.warning(f"Identified {len(concerns)} potential security concerns")

    return concerns

def main():
    """Main function for packet analyzer"""
    logger.info("=" * 70)
    logger.info("  CyberSecToolKit - Network Packet Analyzer")
    logger.info("=" * 70)
    logger.info("AUTHORIZED USE ONLY")
    logger.info("")

    # Check authorization
    auth_service = get_auth_service()
    if not auth_service.is_target_authorized('localhost'):
        logger.error("Not authorized for this operation")
        logger.error("Add 'localhost' to allowed targets in config.yaml")
        return 1

    # Capture and analyze packets
    logger.info("[1] Packet Capture & Analysis")
    logger.info("-" * 70)

    results = analyze_packet_summary(packet_count=100)

    # Display results
    logger.info(f"\nTotal Packets: {results['total_packets']}")

    if results.get('mode') == 'simulation':
        logger.info("Mode: SIMULATION (install scapy for real capture)")

    logger.info("\nProtocol Distribution:")
    protocol_analysis = analyze_protocol_distribution(results)
    for protocol, stats in protocol_analysis['protocol_breakdown'].items():
        logger.info(f"  {protocol}: {stats['count']} ({stats['percentage']}%)")

    logger.info("\nTop Source IPs:")
    for ip, count in list(results['top_sources'].items())[:5]:
        logger.info(f"  {ip}: {count} packets")

    logger.info("\nTop Destination IPs:")
    for ip, count in list(results['top_destinations'].items())[:5]:
        logger.info(f"  {ip}: {count} packets")

    logger.info("\nTop Ports:")
    common_ports = {
        80: 'HTTP', 443: 'HTTPS', 53: 'DNS', 22: 'SSH',
        21: 'FTP', 23: 'Telnet', 25: 'SMTP', 3389: 'RDP'
    }
    for port, count in list(results['top_ports'].items())[:10]:
        service = common_ports.get(port, 'Unknown')
        logger.info(f"  {port} ({service}): {count} packets")

    # Security analysis
    logger.info("\n[2] Security Analysis")
    logger.info("-" * 70)

    concerns = identify_suspicious_traffic(results)

    if concerns:
        logger.warning(f"Found {len(concerns)} potential security concerns:\n")
        for concern in concerns:
            logger.warning(f"[{concern['severity']}] {concern['type']}")
            logger.warning(f"  {concern['description']}")
            if 'port' in concern:
                logger.warning(f"  Port: {concern['port']} ({concern['count']} packets)")
            elif 'percentage' in concern:
                logger.warning(f"  Traffic: {concern['percentage']}%")
            logger.warning("")
    else:
        logger.info("✓ No obvious security concerns detected")

    # Save results
    output_file = './logs/packet_analysis.json'
    os.makedirs('./logs', exist_ok=True)
    with open(output_file, 'w') as f:
        json.dump({
            'analysis': results,
            'security_concerns': concerns,
            'timestamp': datetime.now().isoformat()
        }, f, indent=2)

    logger.info(f"\nResults saved to: {output_file}")
    logger.info("=" * 70)

    return 0

if __name__ == '__main__':
    sys.exit(main())
