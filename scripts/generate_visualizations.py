#!/usr/bin/env python3
"""
CyberSecToolKit - Visualization Generator
Creates graphs and charts from security data
"""

import os
import sys
import json
import csv
from datetime import datetime

print("[*] Checking visualization dependencies...")

try:
    import matplotlib
    matplotlib.use('Agg')  # Use non-interactive backend
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates
    HAS_MATPLOTLIB = True
    print("[+] matplotlib available")
except ImportError:
    print("[-] matplotlib not installed")
    print("[!] Install with: pip install matplotlib")
    HAS_MATPLOTLIB = False

def create_network_traffic_chart(data_file, output_dir):
    """Create network traffic visualization"""
    if not HAS_MATPLOTLIB:
        return None

    print("[*] Creating network traffic chart...")

    try:
        # Read data
        with open(data_file, 'r') as f:
            data = json.load(f)

        if not data:
            print("[-] No data found")
            return None

        # Extract timestamps and bytes
        timestamps = [datetime.fromisoformat(d['timestamp']) for d in data[:100]]  # First 100 samples
        bytes_sent = [d['bytes_sent'] for d in data[:100]]
        bytes_received = [d['bytes_received'] for d in data[:100]]

        # Create figure
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.plot(timestamps, bytes_sent, label='Bytes Sent', color='#00ff00', linewidth=2)
        ax.plot(timestamps, bytes_received, label='Bytes Received', color='#00ffff', linewidth=2)

        ax.set_facecolor('#0a0e27')
        fig.patch.set_facecolor('#0a0e27')
        ax.spines['bottom'].set_color('#00ff00')
        ax.spines['top'].set_color('#00ff00')
        ax.spines['left'].set_color('#00ff00')
        ax.spines['right'].set_color('#00ff00')
        ax.tick_params(colors='#00ff00')

        ax.set_xlabel('Time', color='#00ffff', fontsize=12)
        ax.set_ylabel('Bytes', color='#00ffff', fontsize=12)
        ax.set_title('Network Traffic Over Time', color='#00ffff', fontsize=14, fontweight='bold')
        ax.legend(facecolor='#0a0e27', edgecolor='#00ff00', labelcolor='#00ff00')
        ax.grid(True, alpha=0.3, color='#00ff00')

        # Format x-axis
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
        plt.xticks(rotation=45)

        plt.tight_layout()

        output_file = os.path.join(output_dir, 'network_traffic_chart.png')
        plt.savefig(output_file, dpi=100, facecolor='#0a0e27')
        plt.close()

        print(f"[+] Saved to {output_file}")
        return output_file

    except Exception as e:
        print(f"[-] Error creating network traffic chart: {e}")
        return None

def create_threat_distribution_chart(data_file, output_dir):
    """Create threat type distribution pie chart"""
    if not HAS_MATPLOTLIB:
        return None

    print("[*] Creating threat distribution chart...")

    try:
        # Read data
        with open(data_file, 'r') as f:
            data = json.load(f)

        if not data:
            print("[-] No data found")
            return None

        # Count threat types
        threat_counts = {}
        for entry in data:
            threat_type = entry.get('threat_type', 'Unknown')
            threat_counts[threat_type] = threat_counts.get(threat_type, 0) + 1

        # Create pie chart
        fig, ax = plt.subplots(figsize=(10, 8))

        colors = ['#00ff00', '#ff0000', '#ffff00', '#00ffff']
        explode = [0.05 if count == max(threat_counts.values()) else 0 for count in threat_counts.values()]

        wedges, texts, autotexts = ax.pie(
            threat_counts.values(),
            labels=threat_counts.keys(),
            autopct='%1.1f%%',
            startangle=90,
            colors=colors,
            explode=explode,
            textprops={'color': '#00ff00', 'fontsize': 12}
        )

        for autotext in autotexts:
            autotext.set_color('#000')
            autotext.set_fontweight('bold')

        fig.patch.set_facecolor('#0a0e27')
        ax.set_title('Threat Type Distribution', color='#00ffff', fontsize=14, fontweight='bold', pad=20)

        output_file = os.path.join(output_dir, 'threat_distribution_chart.png')
        plt.savefig(output_file, dpi=100, facecolor='#0a0e27')
        plt.close()

        print(f"[+] Saved to {output_file}")
        return output_file

    except Exception as e:
        print(f"[-] Error creating threat distribution chart: {e}")
        return None

def create_system_metrics_chart(data_file, output_dir):
    """Create system metrics over time chart"""
    if not HAS_MATPLOTLIB:
        return None

    print("[*] Creating system metrics chart...")

    try:
        # Read data
        with open(data_file, 'r') as f:
            data = json.load(f)

        if not data:
            print("[-] No data found")
            return None

        # Extract data
        timestamps = [datetime.fromisoformat(d['timestamp']) for d in data]
        cpu_usage = [d['cpu_usage'] for d in data]
        memory_usage = [d['memory_usage'] for d in data]

        # Create figure with subplots
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))

        # CPU Usage
        ax1.plot(timestamps, cpu_usage, color='#ff0000', linewidth=2, label='CPU Usage')
        ax1.fill_between(timestamps, cpu_usage, alpha=0.3, color='#ff0000')
        ax1.axhline(y=80, color='#ffff00', linestyle='--', label='Warning Threshold')

        ax1.set_facecolor('#0a0e27')
        ax1.spines['bottom'].set_color('#00ff00')
        ax1.spines['top'].set_color('#00ff00')
        ax1.spines['left'].set_color('#00ff00')
        ax1.spines['right'].set_color('#00ff00')
        ax1.tick_params(colors='#00ff00')
        ax1.set_ylabel('CPU Usage (%)', color='#00ffff', fontsize=12)
        ax1.set_title('System Performance Metrics', color='#00ffff', fontsize=14, fontweight='bold')
        ax1.legend(facecolor='#0a0e27', edgecolor='#00ff00', labelcolor='#00ff00')
        ax1.grid(True, alpha=0.3, color='#00ff00')

        # Memory Usage
        ax2.plot(timestamps, memory_usage, color='#00ffff', linewidth=2, label='Memory Usage')
        ax2.fill_between(timestamps, memory_usage, alpha=0.3, color='#00ffff')
        ax2.axhline(y=80, color='#ffff00', linestyle='--', label='Warning Threshold')

        ax2.set_facecolor('#0a0e27')
        ax2.spines['bottom'].set_color('#00ff00')
        ax2.spines['top'].set_color('#00ff00')
        ax2.spines['left'].set_color('#00ff00')
        ax2.spines['right'].set_color('#00ff00')
        ax2.tick_params(colors='#00ff00')
        ax2.set_xlabel('Time', color='#00ffff', fontsize=12)
        ax2.set_ylabel('Memory Usage (%)', color='#00ffff', fontsize=12)
        ax2.legend(facecolor='#0a0e27', edgecolor='#00ff00', labelcolor='#00ff00')
        ax2.grid(True, alpha=0.3, color='#00ff00')

        # Format x-axis
        for ax in [ax1, ax2]:
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
            plt.setp(ax.xaxis.get_majorticklabels(), rotation=45)

        fig.patch.set_facecolor('#0a0e27')
        plt.tight_layout()

        output_file = os.path.join(output_dir, 'system_metrics_chart.png')
        plt.savefig(output_file, dpi=100, facecolor='#0a0e27')
        plt.close()

        print(f"[+] Saved to {output_file}")
        return output_file

    except Exception as e:
        print(f"[-] Error creating system metrics chart: {e}")
        return None

def create_anomaly_timeline(data_file, output_dir):
    """Create anomaly detection timeline"""
    if not HAS_MATPLOTLIB:
        return None

    print("[*] Creating anomaly timeline chart...")

    try:
        # Read data
        with open(data_file, 'r') as f:
            data = json.load(f)

        if not data:
            print("[-] No data found")
            return None

        # Separate normal and anomalous events
        normal_times = []
        anomaly_times = []
        normal_values = []
        anomaly_values = []

        for i, entry in enumerate(data):
            timestamp = datetime.fromisoformat(entry['timestamp'])
            value = entry.get('packets', entry.get('indicators', 1))

            if entry.get('label') == 'anomaly' or entry.get('label') == 'spike':
                anomaly_times.append(timestamp)
                anomaly_values.append(value)
            else:
                normal_times.append(timestamp)
                normal_values.append(value)

        # Create scatter plot
        fig, ax = plt.subplots(figsize=(12, 6))

        ax.scatter(normal_times, normal_values, c='#00ff00', label='Normal', alpha=0.6, s=30)
        ax.scatter(anomaly_times, anomaly_values, c='#ff0000', label='Anomaly', alpha=0.8, s=100, marker='x')

        ax.set_facecolor('#0a0e27')
        fig.patch.set_facecolor('#0a0e27')
        ax.spines['bottom'].set_color('#00ff00')
        ax.spines['top'].set_color('#00ff00')
        ax.spines['left'].set_color('#00ff00')
        ax.spines['right'].set_color('#00ff00')
        ax.tick_params(colors='#00ff00')

        ax.set_xlabel('Time', color='#00ffff', fontsize=12)
        ax.set_ylabel('Activity Level', color='#00ffff', fontsize=12)
        ax.set_title('Anomaly Detection Timeline', color='#00ffff', fontsize=14, fontweight='bold')
        ax.legend(facecolor='#0a0e27', edgecolor='#00ff00', labelcolor='#00ff00')
        ax.grid(True, alpha=0.3, color='#00ff00')

        # Format x-axis
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
        plt.xticks(rotation=45)

        plt.tight_layout()

        output_file = os.path.join(output_dir, 'anomaly_timeline_chart.png')
        plt.savefig(output_file, dpi=100, facecolor='#0a0e27')
        plt.close()

        print(f"[+] Saved to {output_file}")
        return output_file

    except Exception as e:
        print(f"[-] Error creating anomaly timeline: {e}")
        return None

def main():
    print("=" * 60)
    print("  CyberSecToolKit - Visualization Generator")
    print("  Creating Charts and Graphs")
    print("=" * 60)
    print()

    if not HAS_MATPLOTLIB:
        print("[-] matplotlib is required for visualization")
        print("[!] Install with: pip install matplotlib")
        return 1

    # Set up directories
    training_data_dir = "./logs/training_data"
    output_dir = "./logs/visualizations"
    os.makedirs(output_dir, exist_ok=True)

    charts_created = []

    # Create visualizations
    print("\n[1/4] Network Traffic Visualization")
    network_file = f"{training_data_dir}/network_traffic.json"
    if os.path.exists(network_file):
        chart = create_network_traffic_chart(network_file, output_dir)
        if chart:
            charts_created.append(chart)
    else:
        print(f"[-] File not found: {network_file}")
        print("[!] Run generate_training_data.py first")

    print("\n[2/4] Threat Distribution Visualization")
    threat_file = f"{training_data_dir}/threat_events.json"
    if os.path.exists(threat_file):
        chart = create_threat_distribution_chart(threat_file, output_dir)
        if chart:
            charts_created.append(chart)
    else:
        print(f"[-] File not found: {threat_file}")

    print("\n[3/4] System Metrics Visualization")
    system_file = f"{training_data_dir}/system_metrics.json"
    if os.path.exists(system_file):
        chart = create_system_metrics_chart(system_file, output_dir)
        if chart:
            charts_created.append(chart)
    else:
        print(f"[-] File not found: {system_file}")

    print("\n[4/4] Anomaly Timeline Visualization")
    if os.path.exists(network_file):
        chart = create_anomaly_timeline(network_file, output_dir)
        if chart:
            charts_created.append(chart)

    # Summary
    print("\n" + "=" * 60)
    print("  Visualization Complete!")
    print("=" * 60)
    print(f"Charts created: {len(charts_created)}")
    print(f"Output directory: {output_dir}")
    print("\nGenerated visualizations:")
    for chart in charts_created:
        print(f"  - {os.path.basename(chart)}")
    print("\nThese charts can be:")
    print("  - Included in HTML reports")
    print("  - Used for presentations")
    print("  - Analyzed for patterns")
    print("  - Shared with stakeholders")
    print("=" * 60)

    return 0

if __name__ == "__main__":
    sys.exit(main())
