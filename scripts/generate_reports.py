#!/usr/bin/env python3
"""
CyberSecToolKit - Report Generator
Aggregates logs and test results into comprehensive HTML reports
"""

import os
import json
import sys
from datetime import datetime
from pathlib import Path

def aggregate_logs(log_dir="./logs", report_dir="./logs/reports"):
    """
    Aggregates various log files into a single HTML report.
    """
    if not os.path.exists(report_dir):
        os.makedirs(report_dir)

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    report_file = os.path.join(report_dir, f"report_{timestamp}.html")

    print(f"[*] Generating report...")
    print(f"[*] Log directory: {log_dir}")
    print(f"[*] Report directory: {report_dir}")

    with open(report_file, "w") as file:
        # HTML Header with styling
        file.write("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CyberSecToolKit Report</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: 'Courier New', monospace;
            background: linear-gradient(135deg, #0a0e27 0%, #1a1e3e 100%);
            color: #00ff00;
            padding: 2rem;
            line-height: 1.6;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: rgba(0, 0, 0, 0.8);
            border: 2px solid #00ff00;
            border-radius: 10px;
            padding: 2rem;
            box-shadow: 0 0 30px rgba(0, 255, 0, 0.3);
        }
        h1 {
            color: #00ffff;
            text-align: center;
            margin-bottom: 2rem;
            text-shadow: 0 0 20px #00ffff;
            font-size: 2.5rem;
        }
        h2 {
            color: #00ffff;
            margin-top: 2rem;
            margin-bottom: 1rem;
            padding-bottom: 0.5rem;
            border-bottom: 2px solid #00ff00;
            text-shadow: 0 0 10px #00ffff;
        }
        pre {
            background: rgba(0, 0, 0, 0.6);
            border: 1px solid #00ff00;
            border-radius: 5px;
            padding: 1rem;
            overflow-x: auto;
            color: #00ff00;
            margin: 1rem 0;
        }
        .timestamp {
            text-align: center;
            color: #888;
            margin-bottom: 2rem;
            font-size: 1.1rem;
        }
        .section {
            margin: 2rem 0;
            padding: 1.5rem;
            background: rgba(0, 50, 0, 0.3);
            border-left: 4px solid #00ff00;
            border-radius: 5px;
        }
        .no-data {
            color: #ffff00;
            font-style: italic;
            padding: 1rem;
        }
        img {
            max-width: 100%;
            border: 2px solid #00ff00;
            border-radius: 5px;
            margin: 1rem 0;
        }
        .footer {
            text-align: center;
            margin-top: 3rem;
            padding-top: 2rem;
            border-top: 1px solid #333;
            color: #666;
        }
        .anomaly {
            color: #ff0000;
            font-weight: bold;
        }
        .normal {
            color: #00ff00;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🛡️ CyberSecToolKit Report</h1>
        <div class="timestamp">Generated: """ + datetime.now().strftime('%Y-%m-%d %H:%M:%S') + """</div>
""")

        # Reconnaissance Results
        recon_log = os.path.join(log_dir, "reconnaissance_results.log")
        file.write('<div class="section">')
        file.write("<h2>🔍 Reconnaissance Test Results</h2>")
        if os.path.exists(recon_log):
            with open(recon_log, "r") as recon_file:
                file.write("<pre>")
                file.write(recon_file.read())
                file.write("</pre>")
        else:
            file.write('<p class="no-data">No reconnaissance test results found.</p>')
        file.write('</div>')

        # Vulnerability Scan Results
        vuln_log = os.path.join(log_dir, "vulnerability_scan_results.log")
        file.write('<div class="section">')
        file.write("<h2>🛡️ Vulnerability Scan Results</h2>")
        if os.path.exists(vuln_log):
            with open(vuln_log, "r") as vuln_file:
                file.write("<pre>")
                file.write(vuln_file.read())
                file.write("</pre>")
        else:
            file.write('<p class="no-data">No vulnerability scan results found.</p>')
        file.write('</div>')

        # Anomaly Detection Results
        anomaly_log = os.path.join(log_dir, "anomaly_results.json")
        file.write('<div class="section">')
        file.write("<h2>🔬 Anomaly Detection Results</h2>")
        if os.path.exists(anomaly_log):
            try:
                with open(anomaly_log, "r") as anomaly_file:
                    anomaly_data = json.load(anomaly_file)
                    file.write("<pre>")
                    file.write("Live Data Analysis:\n\n")

                    live_data = anomaly_data.get("live_data", [])
                    predictions = anomaly_data.get("predictions", [])

                    if live_data and predictions:
                        for i, (entry, prediction) in enumerate(zip(live_data, predictions), 1):
                            status = '<span class="anomaly">ANOMALY</span>' if prediction == -1 else '<span class="normal">NORMAL</span>'
                            file.write(f"Entry {i}: {entry} - Status: {status}\n")
                    else:
                        file.write("No anomaly detection data available.\n")

                    file.write("</pre>")
            except json.JSONDecodeError:
                file.write('<p class="no-data">Error reading anomaly detection results.</p>')
        else:
            file.write('<p class="no-data">No anomaly detection results found.</p>')
        file.write('</div>')

        # Threat Classification Results
        threat_log = os.path.join(log_dir, "threat_model.json")
        file.write('<div class="section">')
        file.write("<h2>⚔️ Threat Classification Model</h2>")
        if os.path.exists(threat_log):
            try:
                with open(threat_log, "r") as threat_file:
                    threat_data = json.load(threat_file)
                    file.write("<pre>")
                    file.write(json.dumps(threat_data, indent=2))
                    file.write("</pre>")
            except json.JSONDecodeError:
                file.write('<p class="no-data">Error reading threat classification results.</p>')
        else:
            file.write('<p class="no-data">No threat classification results found.</p>')
        file.write('</div>')

        # Aggregated Training Data
        training_data = os.path.join(log_dir, "aggregated_data.csv")
        file.write('<div class="section">')
        file.write("<h2>📊 Training Data Statistics</h2>")
        if os.path.exists(training_data):
            try:
                with open(training_data, "r") as data_file:
                    lines = data_file.readlines()
                    file.write(f"<p>Total data points: {len(lines) - 1}</p>")
                    file.write("<pre>")
                    file.write("".join(lines[:10]))  # Show first 10 lines
                    if len(lines) > 10:
                        file.write(f"\n... and {len(lines) - 10} more rows")
                    file.write("</pre>")
            except Exception as e:
                file.write(f'<p class="no-data">Error reading training data: {e}</p>')
        else:
            file.write('<p class="no-data">No training data found.</p>')
        file.write('</div>')

        # Stress Test Results
        stress_graph = os.path.join(log_dir, "stress_test_graph.png")
        file.write('<div class="section">')
        file.write("<h2>💥 Stress Test Results</h2>")
        if os.path.exists(stress_graph):
            # Copy image to reports directory for access
            import shutil
            report_graph = os.path.join(report_dir, "stress_test_graph.png")
            shutil.copy(stress_graph, report_graph)
            file.write(f"<img src='stress_test_graph.png' alt='Stress Test Graph'>")
        else:
            file.write('<p class="no-data">No stress test graphs found.</p>')
        file.write('</div>')

        # Centralized Logs Summary
        central_log = os.path.join(log_dir, "centralized.log")
        file.write('<div class="section">')
        file.write("<h2>📋 Recent System Logs</h2>")
        if os.path.exists(central_log):
            with open(central_log, "r") as log_file:
                lines = log_file.readlines()
                file.write("<pre>")
                file.write("".join(lines[-50:]))  # Show last 50 lines
                file.write("</pre>")
        else:
            file.write('<p class="no-data">No system logs found.</p>')
        file.write('</div>')

        # Footer
        file.write("""
        <div class="footer">
            <p>Red Team, Blue Team, Purple Team - We Don't Discriminate! 🚀</p>
            <p style="font-size: 0.9rem; margin-top: 0.5rem;">CyberSecToolKit v2.0 | Educational Platform</p>
        </div>
    </div>
</body>
</html>
""")

    print(f"[+] Report generated successfully!")
    print(f"[+] Location: {report_file}")
    print(f"[*] Open in browser: file://{os.path.abspath(report_file)}")

    return report_file

if __name__ == "__main__":
    # Allow custom log directory as command line argument
    log_dir = sys.argv[1] if len(sys.argv) > 1 else "./logs"
    aggregate_logs(log_dir=log_dir)
