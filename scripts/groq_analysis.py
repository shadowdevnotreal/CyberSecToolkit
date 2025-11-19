#!/usr/bin/env python3
"""
CyberSecToolKit - Groq AI Analysis
Uses Groq API for AI-powered security analysis and threat intelligence
"""

import os
import sys
import json
from datetime import datetime
from pathlib import Path

# Add parent directory to path for config import
sys.path.insert(0, str(Path(__file__).parent))

from config import config, is_service_enabled, get_api_key
from logging_utils import setup_logger

# Setup logging
logger = setup_logger(__name__, 'groq_analysis.log')

logger.info("Checking Groq API availability...")

try:
    from groq import Groq
    HAS_GROQ = True
    logger.info("Groq library available")
except ImportError:
    HAS_GROQ = False
    logger.warning("Groq library not installed")
    logger.warning("Install with: pip install groq")

def analyze_network_traffic(data_file):
    """Analyze network traffic data using Groq AI"""
    if not HAS_GROQ:
        logger.warning(" Groq library required")
        return None

    if not is_service_enabled('groq'):
        logger.warning(" Groq API not enabled in config.yaml")
        return None

    api_key = get_api_key('groq')
    if not api_key or api_key == "your_groq_api_key_here":
        logger.warning(" Groq API key not configured")
        logger.warning(" Add your API key to config.yaml")
        return None

    logger.info(f" Analyzing network traffic from {data_file}...")

    try:
        # Load data
        with open(data_file, 'r') as f:
            data = json.load(f)

        # Prepare summary for analysis
        total = len(data)
        anomalies = sum(1 for d in data if d.get('label') == 'anomaly')
        protocols = {}
        for d in data:
            proto = d.get('protocol', 'Unknown')
            protocols[proto] = protocols.get(proto, 0) + 1

        summary = f"""
Network Traffic Analysis Summary:
- Total connections: {total}
- Anomalies detected: {anomalies} ({anomalies/total*100:.1f}%)
- Protocol distribution: {json.dumps(protocols, indent=2)}
- Sample anomaly: {json.dumps(next((d for d in data if d.get('label') == 'anomaly'), {}), indent=2)}
"""

        # Call Groq API
        client = Groq(api_key=api_key)
        model = config.get('groq.model', 'mixtral-8x7b-32768')

        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": "You are a cybersecurity expert analyzing network traffic data. Provide insights on security threats, anomalies, and recommendations."
                },
                {
                    "role": "user",
                    "content": f"Analyze this network traffic data and provide security insights:\n\n{summary}"
                }
            ],
            temperature=0.3,
            max_tokens=1024
        )

        analysis = response.choices[0].message.content

        # Save analysis
        output_dir = "./logs/ai_analysis"
        os.makedirs(output_dir, exist_ok=True)

        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = f"{output_dir}/network_analysis_{timestamp}.txt"

        with open(output_file, 'w') as f:
            f.write("=" * 70 + "\n")
            f.write("  Network Traffic AI Analysis\n")
            f.write(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"  Model: {model}\n")
            f.write("=" * 70 + "\n\n")
            f.write(summary)
            f.write("\n\n")
            f.write("=" * 70 + "\n")
            f.write("  AI Analysis & Recommendations\n")
            f.write("=" * 70 + "\n\n")
            f.write(analysis)
            f.write("\n")

        logger.info(f" Analysis saved to {output_file}")
        print("\n" + "=" * 70)
        print("  AI Analysis Summary")
        print("=" * 70)
        print(analysis[:500] + "..." if len(analysis) > 500 else analysis)
        print("=" * 70)

        return output_file

    except Exception as e:
        logger.warning(f" Error during analysis: {e}")
        return None

def analyze_threat_events(data_file):
    """Analyze threat events using Groq AI"""
    if not HAS_GROQ or not is_service_enabled('groq'):
        return None

    api_key = get_api_key('groq')
    if not api_key or api_key == "your_groq_api_key_here":
        return None

    logger.info(f" Analyzing threat events from {data_file}...")

    try:
        # Load data
        with open(data_file, 'r') as f:
            data = json.load(f)

        # Prepare summary
        total = len(data)
        by_type = {}
        by_severity = {}

        for d in data:
            threat_type = d.get('threat_type', 'Unknown')
            severity = d.get('severity', 'unknown')
            by_type[threat_type] = by_type.get(threat_type, 0) + 1
            by_severity[severity] = by_severity.get(severity, 0) + 1

        high_severity = [d for d in data if d.get('severity') in ['high', 'critical']]

        summary = f"""
Threat Events Analysis Summary:
- Total events: {total}
- Threat type distribution: {json.dumps(by_type, indent=2)}
- Severity distribution: {json.dumps(by_severity, indent=2)}
- High/Critical threats: {len(high_severity)}
- Sample high-severity threat: {json.dumps(high_severity[0] if high_severity else {}, indent=2)}
"""

        # Call Groq API
        client = Groq(api_key=api_key)
        model = config.get('groq.model', 'mixtral-8x7b-32768')

        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": "You are a cybersecurity threat analyst. Analyze threat events and provide actionable security recommendations."
                },
                {
                    "role": "user",
                    "content": f"Analyze these security threat events and provide recommendations:\n\n{summary}"
                }
            ],
            temperature=0.3,
            max_tokens=1024
        )

        analysis = response.choices[0].message.content

        # Save analysis
        output_dir = "./logs/ai_analysis"
        os.makedirs(output_dir, exist_ok=True)

        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = f"{output_dir}/threat_analysis_{timestamp}.txt"

        with open(output_file, 'w') as f:
            f.write("=" * 70 + "\n")
            f.write("  Threat Events AI Analysis\n")
            f.write(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"  Model: {model}\n")
            f.write("=" * 70 + "\n\n")
            f.write(summary)
            f.write("\n\n")
            f.write("=" * 70 + "\n")
            f.write("  AI Analysis & Recommendations\n")
            f.write("=" * 70 + "\n\n")
            f.write(analysis)
            f.write("\n")

        logger.info(f" Analysis saved to {output_file}")
        print("\n" + "=" * 70)
        print("  AI Analysis Summary")
        print("=" * 70)
        print(analysis[:500] + "..." if len(analysis) > 500 else analysis)
        print("=" * 70)

        return output_file

    except Exception as e:
        logger.warning(f" Error during analysis: {e}")
        return None

def analyze_logs_with_ai(log_file):
    """Analyze any log file using Groq AI"""
    if not HAS_GROQ or not is_service_enabled('groq'):
        logger.warning(" Groq AI not available or not enabled")
        return None

    api_key = get_api_key('groq')
    if not api_key or api_key == "your_groq_api_key_here":
        logger.warning(" Groq API key not configured")
        return None

    logger.info(f" Analyzing log file: {log_file}...")

    try:
        # Read log file (last 100 lines)
        with open(log_file, 'r') as f:
            lines = f.readlines()
            log_content = ''.join(lines[-100:])  # Last 100 lines

        # Call Groq API
        client = Groq(api_key=api_key)
        model = config.get('groq.model', 'mixtral-8x7b-32768')

        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": "You are a cybersecurity expert analyzing system logs. Identify potential security issues, anomalies, and provide recommendations."
                },
                {
                    "role": "user",
                    "content": f"Analyze these system logs for security issues:\n\n{log_content}"
                }
            ],
            temperature=0.3,
            max_tokens=1024
        )

        analysis = response.choices[0].message.content

        # Save analysis
        output_dir = "./logs/ai_analysis"
        os.makedirs(output_dir, exist_ok=True)

        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = f"{output_dir}/log_analysis_{timestamp}.txt"

        with open(output_file, 'w') as f:
            f.write("=" * 70 + "\n")
            f.write("  Log File AI Analysis\n")
            f.write(f"  Source: {log_file}\n")
            f.write(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"  Model: {model}\n")
            f.write("=" * 70 + "\n\n")
            f.write(analysis)
            f.write("\n")

        logger.info(f" Analysis saved to {output_file}")
        print("\n" + "=" * 70)
        print("  AI Analysis")
        print("=" * 70)
        print(analysis)
        print("=" * 70)

        return output_file

    except Exception as e:
        logger.warning(f" Error during analysis: {e}")
        return None

def main():
    print("=" * 70)
    print("  CyberSecToolKit - Groq AI Security Analysis")
    print("=" * 70)
    print()

    if not HAS_GROQ:
        logger.warning(" Groq library not installed")
        logger.warning(" Install with: pip install groq")
        return 1

    if not is_service_enabled('groq'):
        logger.warning(" Groq API not enabled in config.yaml")
        logger.warning(" Set groq.enabled to true in config.yaml")
        return 1

    api_key = get_api_key('groq')
    if not api_key or api_key == "your_groq_api_key_here":
        logger.warning(" Groq API key not configured")
        logger.warning(" Add your API key to config.yaml")
        logger.info(" Get API key from: https://console.groq.com/")
        return 1

    logger.info(" Groq AI configured and ready")
    print()

    # Check for available data
    training_data_dir = "./logs/training_data"
    analyses_done = 0

    # Analyze network traffic
    network_file = f"{training_data_dir}/network_traffic.json"
    if os.path.exists(network_file):
        print("\n[1/3] Analyzing Network Traffic Data")
        analyze_network_traffic(network_file)
        analyses_done += 1
    else:
        print(f"\n[!] Network traffic data not found: {network_file}")

    # Analyze threat events
    threat_file = f"{training_data_dir}/threat_events.json"
    if os.path.exists(threat_file):
        print("\n[2/3] Analyzing Threat Events Data")
        analyze_threat_events(threat_file)
        analyses_done += 1
    else:
        print(f"\n[!] Threat events data not found: {threat_file}")

    # Analyze system logs
    log_file = "./logs/centralized.log"
    if os.path.exists(log_file):
        print("\n[3/3] Analyzing System Logs")
        analyze_logs_with_ai(log_file)
        analyses_done += 1
    else:
        print(f"\n[!] System log not found: {log_file}")

    if analyses_done == 0:
        print("\n[!] No data files found to analyze")
        logger.warning(" Run training data generation first (option 8 → 2)")
    else:
        print(f"\n[+] Completed {analyses_done} AI analysis tasks")
        logger.info(" Results saved to ./logs/ai_analysis/")

    return 0

if __name__ == "__main__":
    sys.exit(main())
