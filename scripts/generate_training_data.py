#!/usr/bin/env python3
"""
CyberSecToolKit - Training Data Generator
Generates synthetic security event data for ML model training
"""

import json
import csv
import random
import os
from datetime import datetime, timedelta

def generate_network_traffic(num_samples=1000):
    """Generate synthetic network traffic data"""
    print(f"[*] Generating {num_samples} network traffic samples...")

    data = []

    # Define normal and anomalous patterns
    protocols = ['TCP', 'UDP', 'ICMP', 'HTTP', 'HTTPS', 'DNS', 'SSH']
    normal_ports = [80, 443, 22, 53, 21, 25, 110, 143]
    anomalous_ports = [4444, 6667, 31337, 12345, 27374]  # Known malicious ports

    base_time = datetime.now() - timedelta(days=7)

    for i in range(num_samples):
        # 90% normal traffic, 10% anomalous
        is_anomaly = random.random() < 0.1

        if is_anomaly:
            # Anomalous traffic patterns
            entry = {
                'timestamp': (base_time + timedelta(seconds=i*10)).isoformat(),
                'src_ip': f"192.168.{random.randint(1,255)}.{random.randint(1,255)}",
                'dst_ip': f"10.0.{random.randint(0,255)}.{random.randint(1,255)}",
                'src_port': random.choice(anomalous_ports),
                'dst_port': random.choice(anomalous_ports),
                'protocol': random.choice(protocols),
                'bytes_sent': random.randint(10000, 1000000),  # Large transfers
                'bytes_received': random.randint(10000, 1000000),
                'packets': random.randint(100, 10000),
                'duration': random.randint(100, 10000),  # Long connections
                'flags': random.choice(['SYN_FLOOD', 'PORT_SCAN', 'DATA_EXFIL']),
                'label': 'anomaly'
            }
        else:
            # Normal traffic patterns
            entry = {
                'timestamp': (base_time + timedelta(seconds=i*10)).isoformat(),
                'src_ip': f"192.168.1.{random.randint(1,50)}",
                'dst_ip': f"8.8.{random.randint(0,255)}.{random.randint(1,255)}",
                'src_port': random.randint(49152, 65535),  # Ephemeral ports
                'dst_port': random.choice(normal_ports),
                'protocol': random.choice(['TCP', 'UDP', 'HTTP', 'HTTPS']),
                'bytes_sent': random.randint(100, 5000),
                'bytes_received': random.randint(100, 5000),
                'packets': random.randint(1, 100),
                'duration': random.randint(1, 100),
                'flags': 'NORMAL',
                'label': 'normal'
            }

        data.append(entry)

    return data

def generate_threat_events(num_samples=500):
    """Generate synthetic security threat events"""
    print(f"[*] Generating {num_samples} threat event samples...")

    data = []

    threat_types = ['Malware', 'Phishing', 'DDoS', 'Normal']
    severity_levels = ['low', 'medium', 'high', 'critical']

    base_time = datetime.now() - timedelta(days=7)

    for i in range(num_samples):
        threat_type = random.choices(
            threat_types,
            weights=[0.15, 0.15, 0.10, 0.60]  # 40% threats, 60% normal
        )[0]

        if threat_type == 'Malware':
            severity = random.choices(severity_levels, weights=[0.1, 0.3, 0.4, 0.2])[0]
            indicators = random.randint(5, 20)
        elif threat_type == 'Phishing':
            severity = random.choices(severity_levels, weights=[0.2, 0.5, 0.2, 0.1])[0]
            indicators = random.randint(3, 15)
        elif threat_type == 'DDoS':
            severity = random.choices(severity_levels, weights=[0.1, 0.2, 0.4, 0.3])[0]
            indicators = random.randint(10, 50)
        else:  # Normal
            severity = 'low'
            indicators = random.randint(0, 2)

        entry = {
            'timestamp': (base_time + timedelta(seconds=i*20)).isoformat(),
            'threat_type': threat_type,
            'severity': severity,
            'source_ip': f"10.0.{random.randint(0,255)}.{random.randint(1,255)}",
            'target_ip': f"192.168.1.{random.randint(1,100)}",
            'indicators': indicators,
            'confidence': random.uniform(0.5, 1.0),
            'blocked': threat_type != 'Normal' and random.random() > 0.3,
            'label': threat_type
        }

        data.append(entry)

    return data

def generate_system_metrics(num_samples=200):
    """Generate synthetic system performance metrics"""
    print(f"[*] Generating {num_samples} system metric samples...")

    data = []
    base_time = datetime.now() - timedelta(hours=24)

    for i in range(num_samples):
        # Simulate varying load with occasional spikes
        is_spike = random.random() < 0.05  # 5% spike events

        if is_spike:
            cpu_usage = random.uniform(80, 100)
            memory_usage = random.uniform(85, 100)
            disk_io = random.randint(5000, 10000)
            network_throughput = random.randint(900, 1000)
        else:
            cpu_usage = random.uniform(10, 60)
            memory_usage = random.uniform(20, 70)
            disk_io = random.randint(100, 2000)
            network_throughput = random.randint(100, 500)

        entry = {
            'timestamp': (base_time + timedelta(minutes=i*5)).isoformat(),
            'cpu_usage': round(cpu_usage, 2),
            'memory_usage': round(memory_usage, 2),
            'disk_io': disk_io,
            'network_throughput': network_throughput,
            'active_connections': random.randint(10, 500),
            'processes': random.randint(50, 300),
            'label': 'spike' if is_spike else 'normal'
        }

        data.append(entry)

    return data

def save_to_json(data, filename):
    """Save data to JSON file"""
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"[+] Saved {len(data)} records to {filename}")

def save_to_csv(data, filename):
    """Save data to CSV file"""
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    if not data:
        print("[-] No data to save")
        return

    fieldnames = data[0].keys()
    with open(filename, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

    print(f"[+] Saved {len(data)} records to {filename}")

def main():
    print("=" * 60)
    print("  CyberSecToolKit - Training Data Generator")
    print("  Synthetic Security Data for ML Training")
    print("=" * 60)
    print()

    # Create output directory
    output_dir = "./logs/training_data"
    os.makedirs(output_dir, exist_ok=True)

    # Generate network traffic data
    print("\n[1/3] Generating Network Traffic Data")
    network_data = generate_network_traffic(num_samples=1000)
    save_to_json(network_data, f"{output_dir}/network_traffic.json")
    save_to_csv(network_data, f"{output_dir}/network_traffic.csv")

    # Generate threat events
    print("\n[2/3] Generating Threat Event Data")
    threat_data = generate_threat_events(num_samples=500)
    save_to_json(threat_data, f"{output_dir}/threat_events.json")
    save_to_csv(threat_data, f"{output_dir}/threat_events.csv")

    # Generate system metrics
    print("\n[3/3] Generating System Metrics Data")
    system_data = generate_system_metrics(num_samples=200)
    save_to_json(system_data, f"{output_dir}/system_metrics.json")
    save_to_csv(system_data, f"{output_dir}/system_metrics.csv")

    # Summary
    print("\n" + "=" * 60)
    print("  Generation Complete!")
    print("=" * 60)
    print(f"Total records generated: {len(network_data) + len(threat_data) + len(system_data)}")
    print(f"Output directory: {output_dir}")
    print("\nGenerated datasets:")
    print(f"  - network_traffic.csv/json  ({len(network_data)} records)")
    print(f"  - threat_events.csv/json    ({len(threat_data)} records)")
    print(f"  - system_metrics.csv/json   ({len(system_data)} records)")
    print("\nThese datasets can be used for:")
    print("  - Training ML models")
    print("  - Testing anomaly detection")
    print("  - Validating threat classification")
    print("  - Educational demonstrations")
    print("=" * 60)

if __name__ == "__main__":
    main()
