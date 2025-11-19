#!/usr/bin/env python3
"""
CyberSecToolKit - Interactive Setup Wizard
Intelligent configuration assistant with auto-detection and validation
"""

import os
import sys
import yaml
import secrets
import socket
import subprocess
import requests
from pathlib import Path
from datetime import datetime

# Add scripts to path for logging
sys.path.insert(0, os.path.dirname(__file__))
from logging_utils import setup_logger

# Setup logging
logger = setup_logger(__name__, 'setup_wizard.log')

# Color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def print_banner():
    """Display setup wizard banner"""
    print(Colors.HEADER + "=" * 80)
    print("  CyberSecToolKit - Interactive Setup Wizard")
    print("  Smart Configuration Assistant with Auto-Detection")
    print("=" * 80 + Colors.ENDC)
    print()

def print_success(msg):
    print(f"{Colors.OKGREEN}[✓]{Colors.ENDC} {msg}")

def print_info(msg):
    print(f"{Colors.OKBLUE}[*]{Colors.ENDC} {msg}")

def print_warning(msg):
    print(f"{Colors.WARNING}[!]{Colors.ENDC} {msg}")

def print_error(msg):
    print(f"{Colors.FAIL}[✗]{Colors.ENDC} {msg}")

def get_public_ip():
    """Detect current public IP address"""
    try:
        response = requests.get('https://api.ipify.org?format=json', timeout=5)
        return response.json()['ip']
    except (requests.RequestException, KeyError, ValueError) as e:
        logger.debug(f"Failed to get IP from ipify.org: {e}")
        try:
            response = requests.get('https://ifconfig.me/ip', timeout=5)
            return response.text.strip()
        except (requests.RequestException, ValueError) as e:
            logger.warning(f"Failed to detect public IP address: {e}")
            return None

def get_local_ip():
    """Get local IP address"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except (socket.error, OSError) as e:
        logger.debug(f"Failed to detect local IP via socket: {e}")
        return "127.0.0.1"

def check_port_available(port):
    """Check if a port is available"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('localhost', port))
        sock.close()
        return result != 0  # True if available (connection failed)
    except (socket.error, OSError) as e:
        logger.debug(f"Error checking port {port} availability: {e}")
        return False

def validate_api_key(service, api_key):
    """Validate API key format and optionally test it"""
    if not api_key or api_key == "":
        return False, "API key cannot be empty"

    if len(api_key) < 10:
        return False, "API key seems too short"

    # Service-specific validation
    if service == 'groq':
        if api_key.startswith('gsk_'):
            # Try to validate by making a test call
            try:
                from groq import Groq
                client = Groq(api_key=api_key)
                # Simple test call
                response = client.chat.completions.create(
                    model="mixtral-8x7b-32768",
                    messages=[{"role": "user", "content": "test"}],
                    max_tokens=5
                )
                return True, "API key validated successfully!"
            except ImportError:
                return True, "API key format valid (install groq library to test)"
            except Exception as e:
                return False, f"API key validation failed: {str(e)}"
        else:
            return False, "Groq API keys should start with 'gsk_'"

    return True, "API key format looks valid"

def test_safe_target(target):
    """Test connectivity to a target"""
    print_info(f"Testing connectivity to {target}...")
    try:
        response = requests.get(f"http://{target}", timeout=5)
        print_success(f"Target {target} is reachable (HTTP {response.status_code})")
        return True
    except requests.exceptions.Timeout:
        print_warning(f"Target {target} timed out")
        return False
    except requests.exceptions.ConnectionError:
        print_warning(f"Could not connect to {target}")
        return False
    except Exception as e:
        print_warning(f"Error testing {target}: {str(e)}")
        return False

def generate_secure_secret():
    """Generate a cryptographically secure secret key"""
    return secrets.token_urlsafe(64)

def prompt_yes_no(question, default=True):
    """Prompt for yes/no answer"""
    default_str = "Y/n" if default else "y/N"
    while True:
        response = input(f"{Colors.OKCYAN}[?]{Colors.ENDC} {question} [{default_str}]: ").strip().lower()
        if not response:
            return default
        if response in ['y', 'yes']:
            return True
        if response in ['n', 'no']:
            return False
        print_warning("Please answer 'y' or 'n'")

def prompt_input(question, default=None, required=True):
    """Prompt for text input"""
    default_str = f" [{default}]" if default else ""
    while True:
        response = input(f"{Colors.OKCYAN}[?]{Colors.ENDC} {question}{default_str}: ").strip()
        if not response and default:
            return default
        if response or not required:
            return response
        print_warning("This field is required")

def setup_network_detection():
    """Detect and configure network settings"""
    print()
    print(Colors.BOLD + "━" * 80)
    print("  NETWORK DETECTION")
    print("━" * 80 + Colors.ENDC)
    print()

    # Detect IPs
    print_info("Detecting network configuration...")
    public_ip = get_public_ip()
    local_ip = get_local_ip()

    if public_ip:
        print_success(f"Public IP detected: {public_ip}")
    else:
        print_warning("Could not detect public IP")

    print_success(f"Local IP detected: {local_ip}")

    # Suggest IP restrictions
    print()
    print_info("For security, you should restrict access to your IP address only")

    use_public_ip = False
    if public_ip:
        use_public_ip = prompt_yes_no(f"Restrict cloud deployments to your public IP ({public_ip})?", True)

    if use_public_ip:
        allowed_ips = [f"{public_ip}/32"]
        print_success(f"Cloud access restricted to: {public_ip}/32")
    else:
        custom_ip = prompt_input("Enter custom IP/CIDR (or press Enter for 0.0.0.0/0)", "0.0.0.0/0", False)
        allowed_ips = [custom_ip]
        if custom_ip == "0.0.0.0/0":
            print_warning("WARNING: This allows access from ANY IP address!")

    return {
        'public_ip': public_ip,
        'local_ip': local_ip,
        'allowed_ips': allowed_ips
    }

def setup_api_keys():
    """Configure API keys"""
    print()
    print(Colors.BOLD + "━" * 80)
    print("  API KEYS CONFIGURATION")
    print("━" * 80 + Colors.ENDC)
    print()

    api_keys = {}

    # Groq API
    print_info("Groq AI - AI-powered security analysis")
    print_info("Get your free API key: https://console.groq.com/")
    if prompt_yes_no("Configure Groq API?", True):
        while True:
            groq_key = prompt_input("Groq API key", required=False)
            if not groq_key:
                api_keys['groq'] = {'enabled': False, 'api_key': ''}
                break

            valid, msg = validate_api_key('groq', groq_key)
            if valid:
                print_success(msg)
                api_keys['groq'] = {
                    'enabled': True,
                    'api_key': groq_key,
                    'model': 'mixtral-8x7b-32768'
                }
                break
            else:
                print_error(msg)
                if not prompt_yes_no("Try again?", True):
                    api_keys['groq'] = {'enabled': False, 'api_key': ''}
                    break
    else:
        api_keys['groq'] = {'enabled': False, 'api_key': ''}

    print()

    # VirusTotal API (optional)
    print_info("VirusTotal - Malware and threat intelligence")
    print_info("Get your API key: https://www.virustotal.com/gui/my-apikey")
    if prompt_yes_no("Configure VirusTotal API?", False):
        vt_key = prompt_input("VirusTotal API key", required=False)
        api_keys['virustotal'] = {
            'enabled': bool(vt_key),
            'api_key': vt_key or ''
        }
    else:
        api_keys['virustotal'] = {'enabled': False, 'api_key': ''}

    print()

    # AbuseIPDB API (optional)
    print_info("AbuseIPDB - IP reputation checking")
    print_info("Get your API key: https://www.abuseipdb.com/account/api")
    if prompt_yes_no("Configure AbuseIPDB API?", False):
        abuse_key = prompt_input("AbuseIPDB API key", required=False)
        api_keys['abuseipdb'] = {
            'enabled': bool(abuse_key),
            'api_key': abuse_key or ''
        }
    else:
        api_keys['abuseipdb'] = {'enabled': False, 'api_key': ''}

    print()

    # Shodan API (optional)
    print_info("Shodan - Internet-wide scanning")
    print_info("Get your API key: https://account.shodan.io/")
    if prompt_yes_no("Configure Shodan API?", False):
        shodan_key = prompt_input("Shodan API key", required=False)
        api_keys['shodan'] = {
            'enabled': bool(shodan_key),
            'api_key': shodan_key or ''
        }
    else:
        api_keys['shodan'] = {'enabled': False, 'api_key': ''}

    return api_keys

def setup_authentication():
    """Configure authentication"""
    print()
    print(Colors.BOLD + "━" * 80)
    print("  AUTHENTICATION SETUP")
    print("━" * 80 + Colors.ENDC)
    print()

    print_warning("IMPORTANT: Change the default credentials for security!")
    print()

    username = prompt_input("Admin username", "admin")

    while True:
        password = prompt_input("Admin password", "password")
        if len(password) < 8:
            print_warning("Password should be at least 8 characters")
            if not prompt_yes_no("Use anyway?", False):
                continue
        break

    session_timeout = prompt_input("Session timeout (minutes)", "60")

    return {
        'admin': {
            'username': username,
            'password': password
        },
        'session_timeout': int(session_timeout)
    }

def setup_authorized_targets():
    """Configure authorized penetration testing targets"""
    print()
    print(Colors.BOLD + "━" * 80)
    print("  AUTHORIZED TARGETS")
    print("━" * 80 + Colors.ENDC)
    print()

    print_warning("LEGAL WARNING: Only add targets you have WRITTEN AUTHORIZATION to test!")
    print()

    targets = ['localhost', '127.0.0.1']

    # Suggest safe testing targets
    print_info("Safe testing targets for practice:")
    safe_targets = {
        '1': ('testphp.vulnweb.com', 'Acunetix Test Site'),
        '2': ('demo.testfire.net', 'Altoro Mutual Demo'),
        '3': ('scanme.nmap.org', 'Nmap Scan Test'),
    }

    for key, (target, desc) in safe_targets.items():
        print(f"  {key}. {target} - {desc}")

    print()
    if prompt_yes_no("Add safe testing targets?", True):
        for target, desc in safe_targets.values():
            targets.append(target)
            print_success(f"Added: {target}")

    print()
    if prompt_yes_no("Add custom authorized targets?", False):
        print_info("Enter targets one per line (empty line to finish)")
        while True:
            target = prompt_input("Target IP/domain", required=False)
            if not target:
                break
            targets.append(target)
            print_success(f"Added: {target}")

    return targets

def create_config_file(config_data):
    """Create the config.yaml file"""
    print()
    print(Colors.BOLD + "━" * 80)
    print("  CREATING CONFIGURATION")
    print("━" * 80 + Colors.ENDC)
    print()

    config_path = Path('config.yaml')

    if config_path.exists():
        print_warning("config.yaml already exists!")
        if not prompt_yes_no("Overwrite existing configuration?", False):
            print_info("Keeping existing configuration")
            return False
        # Backup existing config
        backup_path = f"config.yaml.backup.{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        config_path.rename(backup_path)
        print_success(f"Existing config backed up to: {backup_path}")

    # Write configuration
    with open(config_path, 'w') as f:
        f.write("""# CyberSecToolKit Configuration File
# Generated by Interactive Setup Wizard
# WARNING: This file is gitignored - never commit to version control!

# =============================================================================
# API Keys and Credentials
# =============================================================================

""")

        # Write API keys
        yaml.dump(config_data['api_keys'], f, default_flow_style=False)

        f.write("""
# =============================================================================
# Application Settings
# =============================================================================

# Web Dashboard Configuration
""")
        yaml.dump({'web': config_data['web']}, f, default_flow_style=False)

        f.write("\n# Authentication\n")
        yaml.dump({'auth': config_data['auth']}, f, default_flow_style=False)

        f.write("""
# Logging Configuration
logging:
  level: "INFO"
  log_dir: "./logs"
  max_log_size_mb: 100
  backup_count: 5

# Machine Learning Settings
ml:
  training_data_dir: "./logs/training_data"
  models_dir: "./models"
  auto_train: false
  min_samples_for_training: 100

# Security Settings - Offensive Toolkit Configuration
""")
        yaml.dump({'security': config_data['security']}, f, default_flow_style=False)

        f.write("""
# Report Generation
reports:
  output_dir: "./logs/reports"
  include_charts: true
  auto_generate: true
  retention_days: 90

# Notification Settings (Optional)
notifications:
  enabled: false
  email:
    smtp_server: "smtp.gmail.com"
    smtp_port: 587
    from_address: ""
    to_address: ""
    username: ""
    password: ""
  slack:
    webhook_url: ""
    enabled: false

# =============================================================================
# Feature Flags - Offensive Security Toolkit
# =============================================================================
features:
  enable_ml_analysis: true
  enable_threat_intelligence: true
  enable_automated_response: false
  enable_cloud_deployment: true
  enable_reconnaissance: true
  enable_vulnerability_scanning: true
  enable_exploitation_tools: true
  enable_post_exploitation: false

# =============================================================================
# Legal & Compliance
# =============================================================================
legal:
  disclaimer_acknowledged: true
  engagement:
    client_name: ""
    authorization_date: ""
    scope: ""
    rules_of_engagement: ""
  audit_logging_enabled: true
  audit_log_retention_days: 365
""")

    print_success(f"Configuration created: {config_path.absolute()}")
    return True

def test_configuration():
    """Test the configuration"""
    print()
    print(Colors.BOLD + "━" * 80)
    print("  TESTING CONFIGURATION")
    print("━" * 80 + Colors.ENDC)
    print()

    try:
        sys.path.insert(0, str(Path(__file__).parent))
        from config import config

        print_success("Configuration loaded successfully")

        # Test web settings
        secret_key = config.get('web.secret_key')
        if secret_key and len(secret_key) > 32:
            print_success(f"Secure secret key configured ({len(secret_key)} chars)")

        # Test auth
        admin_user = config.get('auth.admin.username')
        if admin_user:
            print_success(f"Admin user configured: {admin_user}")

        # Test Groq if enabled
        if config.get('groq.enabled'):
            print_info("Testing Groq API...")
            try:
                from groq import Groq
                api_key = config.get('groq.api_key')
                client = Groq(api_key=api_key)
                response = client.chat.completions.create(
                    model="mixtral-8x7b-32768",
                    messages=[{
                        "role": "user",
                        "content": "Respond with 'OK' if you can read this"
                    }],
                    max_tokens=10
                )
                print_success("Groq API connection successful!")
                print_info(f"Test response: {response.choices[0].message.content}")
            except ImportError:
                print_warning("Groq library not installed (run: pip install groq)")
            except Exception as e:
                print_error(f"Groq API test failed: {str(e)}")

        return True

    except Exception as e:
        print_error(f"Configuration test failed: {str(e)}")
        return False

def main():
    """Main setup wizard flow"""
    print_banner()

    print(Colors.WARNING + "⚠️  LEGAL WARNING ⚠️" + Colors.ENDC)
    print("This is a professional offensive security toolkit.")
    print("You MUST have written authorization before testing any target.")
    print("Unauthorized access to computer systems is ILLEGAL.")
    print()

    if not prompt_yes_no("I understand and have proper authorization", False):
        print_error("Setup cancelled - authorization not confirmed")
        return 1

    print()
    print_success("Starting interactive setup wizard...")

    # Gather all configuration
    config_data = {}

    # Network detection
    network_config = setup_network_detection()

    # API keys
    config_data['api_keys'] = setup_api_keys()

    # Authentication
    config_data['auth'] = setup_authentication()

    # Web configuration
    print()
    print_info("Checking web dashboard port availability...")
    port = 5000
    if not check_port_available(port):
        print_warning(f"Port {port} is already in use")
        port = int(prompt_input("Enter alternative port", "5001"))

    config_data['web'] = {
        'host': '0.0.0.0',
        'port': port,
        'secret_key': generate_secure_secret(),
        'debug': False
    }
    print_success(f"Web dashboard will run on port {port}")

    # Security targets
    config_data['security'] = {
        'allowed_targets': setup_authorized_targets(),
        'rate_limit': 100,
        'require_admin_for_offensive_tools': True,
        'authorization_required': True,
        'allowed_ips': network_config['allowed_ips']
    }

    # Create config file
    if not create_config_file(config_data):
        print_warning("Configuration not created")
        return 1

    # Test configuration
    test_configuration()

    # Final summary
    print()
    print(Colors.BOLD + "=" * 80)
    print("  SETUP COMPLETE!")
    print("=" * 80 + Colors.ENDC)
    print()
    print_success("CyberSecToolKit is now configured")
    print()
    print("Next steps:")
    print(f"  1. Start web dashboard: {Colors.OKBLUE}python3 web/gui_server.py{Colors.ENDC}")
    print(f"  2. Run CLI tools: {Colors.OKBLUE}python3 scripts/reconnaissance_tests.py --target <target>{Colors.ENDC}")
    print(f"  3. View help: {Colors.OKBLUE}./CyberSecToolKit.sh{Colors.ENDC}")
    print()
    print_warning("Remember: Only test authorized targets!")
    print()

    return 0

if __name__ == '__main__':
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print()
        print_warning("Setup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print_error(f"Setup failed: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
