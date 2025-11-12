#!/usr/bin/env python3
"""
CyberSecToolKit - Stress Testing Module
Adaptive load testing with ML-based anomaly detection
Educational use only - simulated stress testing
"""

import random
import time
import logging
import json
import os
import sys
from datetime import datetime

print("[*] Stress Testing Module")
print("[!] Educational tool - simulated stress testing only")
print()

# Check for ML libraries
try:
    from sklearn.ensemble import IsolationForest
    import numpy as np
    HAS_ML = True
except ImportError:
    HAS_ML = False
    print("[-] scikit-learn not available - using basic simulation mode")
    print("[!] Install with: pip install scikit-learn numpy")

# Configure logging
os.makedirs("./logs", exist_ok=True)
logging.basicConfig(
    filename="./logs/stress_test.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def simulate_network_latency(threads, base_latency=50, stress_factor=1.5):
    """
    Simulate network latency based on thread count
    In real scenarios, this would measure actual response times
    """
    # Simulate realistic latency patterns
    base = base_latency + (threads * stress_factor)
    noise = random.uniform(-10, 20)
    latency = max(10, base + noise)

    # Add occasional spikes to simulate real-world behavior
    if random.random() < 0.1:  # 10% chance of spike
        latency *= random.uniform(1.5, 3.0)

    return round(latency, 2)

def simulate_cpu_usage(threads, base_cpu=20):
    """Simulate CPU usage based on load"""
    cpu = base_cpu + (threads * 2.5) + random.uniform(-5, 5)
    return min(100, max(0, round(cpu, 2)))

def simulate_memory_usage(threads, base_mem=30):
    """Simulate memory usage based on load"""
    mem = base_mem + (threads * 1.8) + random.uniform(-3, 3)
    return min(100, max(0, round(mem, 2)))

def adaptive_stress_test(target="localhost", initial_threads=10, max_threads=50, duration=60):
    """
    Adaptive stress test with ML-based anomaly detection

    Args:
        target: Target system (educational - not actually tested)
        initial_threads: Starting number of threads
        max_threads: Maximum threads to test
        duration: Test duration in seconds
    """
    print(f"[*] Target: {target} (simulated)")
    print(f"[*] Initial threads: {initial_threads}")
    print(f"[*] Max threads: {max_threads}")
    print(f"[*] Duration: {duration}s")
    print()

    metrics = []
    results = {
        'target': target,
        'start_time': datetime.now().isoformat(),
        'initial_threads': initial_threads,
        'max_threads': max_threads,
        'duration': duration,
        'data_points': []
    }

    if HAS_ML:
        print("[+] ML-based adaptive testing enabled")
        model = IsolationForest(contamination=0.15, random_state=42)
    else:
        print("[+] Basic threshold-based testing")
        model = None

    print()
    print("=" * 70)
    print("  Stress Test Running...")
    print("=" * 70)
    print(f"{'Threads':<10} {'Latency (ms)':<15} {'CPU %':<10} {'Memory %':<12} {'Status'}")
    print("-" * 70)

    # Phase 1: Collect baseline data
    print("\n[Phase 1: Baseline Collection]")
    for threads in range(initial_threads, min(initial_threads + 10, max_threads), 2):
        latency = simulate_network_latency(threads)
        cpu = simulate_cpu_usage(threads)
        memory = simulate_memory_usage(threads)

        metrics.append([threads, latency, cpu, memory])

        data_point = {
            'threads': threads,
            'latency': latency,
            'cpu_usage': cpu,
            'memory_usage': memory,
            'timestamp': time.time(),
            'status': 'baseline'
        }
        results['data_points'].append(data_point)

        print(f"{threads:<10} {latency:<15.2f} {cpu:<10.2f} {memory:<12.2f} {'Normal'}")
        logging.info(f"Baseline - Threads: {threads}, Latency: {latency}ms, CPU: {cpu}%, Memory: {memory}%")

        time.sleep(0.5)

    # Train model if available
    if HAS_ML and len(metrics) >= 5:
        print("\n[+] Training anomaly detection model...")
        model.fit(metrics)
        print("[+] Model trained on baseline data")

    # Phase 2: Adaptive load testing
    print("\n[Phase 2: Adaptive Load Testing]")
    anomaly_detected = False

    current_threads = initial_threads + 10
    while current_threads <= max_threads and not anomaly_detected:
        latency = simulate_network_latency(current_threads)
        cpu = simulate_cpu_usage(current_threads)
        memory = simulate_memory_usage(current_threads)

        # Check for anomalies
        is_anomaly = False
        if HAS_ML and model:
            prediction = model.predict([[current_threads, latency, cpu, memory]])
            is_anomaly = (prediction[0] == -1)
        else:
            # Simple threshold-based detection
            is_anomaly = (latency > 500 or cpu > 85 or memory > 90)

        status = "ANOMALY!" if is_anomaly else "Normal"

        data_point = {
            'threads': current_threads,
            'latency': latency,
            'cpu_usage': cpu,
            'memory_usage': memory,
            'timestamp': time.time(),
            'status': 'anomaly' if is_anomaly else 'normal'
        }
        results['data_points'].append(data_point)

        print(f"{current_threads:<10} {latency:<15.2f} {cpu:<10.2f} {memory:<12.2f} {status}")
        logging.info(f"Test - Threads: {current_threads}, Latency: {latency}ms, CPU: {cpu}%, Memory: {memory}%, Anomaly: {is_anomaly}")

        if is_anomaly:
            print(f"\n[!] Anomaly detected at {current_threads} threads!")
            print(f"[!] Latency: {latency}ms, CPU: {cpu}%, Memory: {memory}%")
            print("[!] Reducing load to prevent system stress")
            logging.warning(f"Anomaly detected at {current_threads} threads. Latency: {latency}ms")
            anomaly_detected = True
            break

        metrics.append([current_threads, latency, cpu, memory])
        current_threads += 2
        time.sleep(0.5)

    results['end_time'] = datetime.now().isoformat()
    results['anomaly_detected'] = anomaly_detected
    results['max_threads_tested'] = current_threads

    # Save results
    output_file = f"./logs/stress_test_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)

    # Summary
    print()
    print("=" * 70)
    print("  Test Complete!")
    print("=" * 70)
    print(f"Total data points: {len(results['data_points'])}")
    print(f"Max threads tested: {current_threads}")
    print(f"Anomaly detected: {'Yes' if anomaly_detected else 'No'}")
    print(f"Results saved to: {output_file}")
    print("=" * 70)

    return results

def run_system_stress_test():
    """Interactive stress test runner"""
    print("=" * 70)
    print("  CyberSecToolKit - Adaptive Stress Testing")
    print("  Educational Simulation Mode")
    print("=" * 70)
    print()

    # Get parameters
    print("[*] Configure stress test parameters:")
    print()

    target = input("Target system [localhost]: ").strip() or "localhost"

    try:
        initial_threads = int(input("Initial thread count [10]: ").strip() or "10")
        max_threads = int(input("Maximum thread count [50]: ").strip() or "50")
        duration = int(input("Test duration in seconds [60]: ").strip() or "60")
    except ValueError:
        print("[-] Invalid input, using defaults")
        initial_threads = 10
        max_threads = 50
        duration = 60

    print()
    print("[!] IMPORTANT: This is an EDUCATIONAL simulation")
    print("[!] No actual network stress is performed")
    print()

    confirm = input("Start stress test simulation? [y/N]: ").strip().lower()
    if confirm != 'y':
        print("[*] Test cancelled")
        return

    print()

    # Run test
    results = adaptive_stress_test(
        target=target,
        initial_threads=initial_threads,
        max_threads=max_threads,
        duration=duration
    )

    return results

if __name__ == "__main__":
    try:
        run_system_stress_test()
    except KeyboardInterrupt:
        print("\n\n[!] Test interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n[-] Error during stress test: {e}")
        logging.error(f"Stress test error: {e}")
        sys.exit(1)
