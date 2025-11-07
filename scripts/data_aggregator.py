#!/usr/bin/env python3
"""
Data Aggregation Module
Aggregates logs for ML training
"""
import os
import json
import csv
from datetime import datetime

def aggregate_logs(log_dir="./logs", output_file="./logs/aggregated_data.csv"):
    """Aggregates all log files into a unified dataset."""

    print("[+] Aggregating logs into dataset...")
    data = []
    files_processed = 0

    if not os.path.exists(log_dir):
        print(f"[-] Log directory {log_dir} not found")
        return

    for log_file in os.listdir(log_dir):
        if log_file.endswith(".json"):
            file_path = os.path.join(log_dir, log_file)
            try:
                with open(file_path, "r") as file:
                    log_data = json.load(file)
                    # Extract relevant data
                    if isinstance(log_data, dict):
                        entry = {
                            'timestamp': log_data.get('timestamp', datetime.now().isoformat()),
                            'source': log_file,
                            'data': str(log_data)
                        }
                        data.append(entry)
                        files_processed += 1
            except Exception as e:
                print(f"[-] Failed to process {log_file}: {e}")

    if not data:
        print("[!] No data found to aggregate")
        return

    # Write to CSV
    with open(output_file, "w", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=['timestamp', 'source', 'data'])
        writer.writeheader()
        writer.writerows(data)

    print(f"[+] Processed {files_processed} files")
    print(f"[+] Aggregated data saved to {output_file}")

if __name__ == "__main__":
    aggregate_logs()
