#!/usr/bin/env python3
"""
Performance Monitoring and Optimization
System resource monitoring for CyberSecToolKit
"""
import psutil
import time
import json
import threading
from collections import deque
from datetime import datetime
import os

class PerformanceMonitor:
    def __init__(self, max_samples=1000):
        self.max_samples = max_samples
        self.metrics = {
            'cpu': deque(maxlen=max_samples),
            'memory': deque(maxlen=max_samples),
            'network': deque(maxlen=max_samples),
            'disk': deque(maxlen=max_samples)
        }
        self.monitoring = False
        self.monitor_thread = None

    def start_monitoring(self, interval=1):
        """Start continuous performance monitoring"""
        self.monitoring = True
        self.monitor_thread = threading.Thread(target=self._monitor_loop, args=(interval,))
        self.monitor_thread.daemon = True
        self.monitor_thread.start()
        print(f"[+] Performance monitoring started (interval: {interval}s)")

    def stop_monitoring(self):
        """Stop performance monitoring"""
        self.monitoring = False
        if self.monitor_thread:
            self.monitor_thread.join()
        print("[+] Performance monitoring stopped")

    def _monitor_loop(self, interval):
        """Main monitoring loop"""
        while self.monitoring:
            timestamp = datetime.now().isoformat()

            # CPU usage
            cpu_percent = psutil.cpu_percent(interval=None)
            self.metrics['cpu'].append({'timestamp': timestamp, 'value': cpu_percent})

            # Memory usage
            memory = psutil.virtual_memory()
            self.metrics['memory'].append({
                'timestamp': timestamp,
                'value': memory.percent,
                'available': memory.available,
                'total': memory.total
            })

            # Network I/O
            network = psutil.net_io_counters()
            self.metrics['network'].append({
                'timestamp': timestamp,
                'bytes_sent': network.bytes_sent,
                'bytes_recv': network.bytes_recv
            })

            # Disk I/O
            disk = psutil.disk_io_counters()
            if disk:
                self.metrics['disk'].append({
                    'timestamp': timestamp,
                    'read_bytes': disk.read_bytes,
                    'write_bytes': disk.write_bytes
                })

            time.sleep(interval)

    def get_performance_summary(self):
        """Get current performance summary"""
        if not self.metrics['cpu']:
            return {"error": "No performance data available"}

        current_cpu = list(self.metrics['cpu'])[-1]['value']
        current_memory = list(self.metrics['memory'])[-1]['value']

        # Calculate averages for last 10 samples
        recent_cpu = list(self.metrics['cpu'])[-10:]
        recent_memory = list(self.metrics['memory'])[-10:]

        avg_cpu = sum(m['value'] for m in recent_cpu) / len(recent_cpu)
        avg_memory = sum(m['value'] for m in recent_memory) / len(recent_memory)

        return {
            'current': {
                'cpu_percent': round(current_cpu, 2),
                'memory_percent': round(current_memory, 2)
            },
            'average_recent': {
                'cpu_percent': round(avg_cpu, 2),
                'memory_percent': round(avg_memory, 2)
            },
            'recommendations': self._get_performance_recommendations(avg_cpu, avg_memory)
        }

    def _get_performance_recommendations(self, avg_cpu, avg_memory):
        """Generate performance optimization recommendations"""
        recommendations = []

        if avg_cpu > 80:
            recommendations.append("⚠️  High CPU usage detected. Consider reducing concurrent scans.")
        if avg_memory > 85:
            recommendations.append("⚠️  High memory usage detected. Consider increasing system memory.")
        if avg_cpu < 20 and avg_memory < 30:
            recommendations.append("✓ System resources are underutilized. You can increase scan intensity.")
        if len(recommendations) == 0:
            recommendations.append("✓ System performance is optimal")

        return recommendations

    def save_metrics_to_file(self, filename='./logs/performance_metrics.json'):
        """Save current metrics to a file"""
        os.makedirs(os.path.dirname(filename), exist_ok=True)

        data = {
            'timestamp': datetime.now().isoformat(),
            'cpu': list(self.metrics['cpu']),
            'memory': list(self.metrics['memory']),
            'network': list(self.metrics['network']),
            'disk': list(self.metrics['disk'])
        }

        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)

        print(f"[+] Performance metrics saved to {filename}")

    def print_summary(self):
        """Print a summary of current performance"""
        summary = self.get_performance_summary()

        if 'error' in summary:
            print(f"[-] {summary['error']}")
            return

        print("\n" + "="*60)
        print("PERFORMANCE SUMMARY")
        print("="*60)
        print(f"\nCurrent Metrics:")
        print(f"  CPU Usage:    {summary['current']['cpu_percent']}%")
        print(f"  Memory Usage: {summary['current']['memory_percent']}%")

        print(f"\nRecent Average (last 10 samples):")
        print(f"  CPU Usage:    {summary['average_recent']['cpu_percent']}%")
        print(f"  Memory Usage: {summary['average_recent']['memory_percent']}%")

        print(f"\nRecommendations:")
        for rec in summary['recommendations']:
            print(f"  {rec}")

        print("="*60 + "\n")

# Global monitor instance
performance_monitor = PerformanceMonitor()

if __name__ == "__main__":
    import sys

    print("[+] CyberSecToolKit - Performance Monitor")
    print()

    # Start monitoring
    performance_monitor.start_monitoring(interval=1)

    try:
        print("[+] Monitoring system performance...")
        print("[+] Press Ctrl+C to stop and view summary")
        print()

        # Monitor for specified duration or until interrupted
        duration = int(sys.argv[1]) if len(sys.argv) > 1 else 30
        for i in range(duration):
            time.sleep(1)
            if (i + 1) % 10 == 0:
                performance_monitor.print_summary()

    except KeyboardInterrupt:
        print("\n[+] Stopping monitoring...")

    finally:
        performance_monitor.stop_monitoring()
        performance_monitor.print_summary()
        performance_monitor.save_metrics_to_file()
