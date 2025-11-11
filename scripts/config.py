#!/usr/bin/env python3
"""
CyberSecToolKit - Configuration Manager
Loads and manages application configuration from config.yaml
"""

import os
import sys
import yaml
from pathlib import Path

class Config:
    """Configuration manager singleton"""

    _instance = None
    _config = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Config, cls).__new__(cls)
            cls._instance._load_config()
        return cls._instance

    def _load_config(self):
        """Load configuration from config.yaml"""
        config_path = Path(__file__).parent.parent / "config.yaml"
        example_path = Path(__file__).parent.parent / "config.yaml.example"

        if not config_path.exists():
            if example_path.exists():
                print(f"[!] config.yaml not found. Please copy config.yaml.example to config.yaml")
                print(f"[!] Command: cp {example_path} {config_path}")
            else:
                print("[!] Neither config.yaml nor config.yaml.example found!")

            # Load defaults
            self._config = self._get_defaults()
            return

        try:
            with open(config_path, 'r') as f:
                self._config = yaml.safe_load(f)
            print(f"[+] Configuration loaded from {config_path}")
        except Exception as e:
            print(f"[-] Error loading config: {e}")
            print("[!] Using default configuration")
            self._config = self._get_defaults()

    def _get_defaults(self):
        """Return default configuration"""
        return {
            'groq': {'enabled': False, 'api_key': '', 'model': 'mixtral-8x7b-32768'},
            'virustotal': {'enabled': False, 'api_key': ''},
            'abuseipdb': {'enabled': False, 'api_key': ''},
            'shodan': {'enabled': False, 'api_key': ''},
            'web': {'host': '0.0.0.0', 'port': 5000, 'debug': False},
            'auth': {
                'admin': {'username': 'admin', 'password': 'admin_password'},
                'session_timeout': 60
            },
            'logging': {'level': 'INFO', 'log_dir': './logs'},
            'ml': {
                'training_data_dir': './logs/training_data',
                'models_dir': './models',
                'auto_train': False
            },
            'security': {
                'allowed_targets': ['192.168.56.101', '192.168.56.102', '10.0.0.100', 'localhost', '127.0.0.1'],
                'rate_limit': 60
            },
            'reports': {'output_dir': './logs/reports', 'include_charts': True},
            'features': {
                'enable_ml_analysis': True,
                'enable_threat_intelligence': True
            }
        }

    def get(self, key_path, default=None):
        """
        Get configuration value using dot notation
        Example: config.get('groq.api_key')
        """
        keys = key_path.split('.')
        value = self._config

        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default

        return value

    def is_enabled(self, service):
        """Check if a service is enabled"""
        return self.get(f'{service}.enabled', False)

    def get_api_key(self, service):
        """Get API key for a service"""
        return self.get(f'{service}.api_key', '')

    def get_allowed_targets(self):
        """Get list of whitelisted scan targets"""
        return self.get('security.allowed_targets', [])

    def get_admin_credentials(self):
        """Get admin credentials"""
        username = self.get('auth.admin.username', 'admin')
        password = self.get('auth.admin.password', 'admin_password')
        return username, password

# Global config instance
config = Config()

# Convenience functions
def get_config(key_path, default=None):
    """Get configuration value"""
    return config.get(key_path, default)

def is_service_enabled(service):
    """Check if a service is enabled"""
    return config.is_enabled(service)

def get_api_key(service):
    """Get API key for a service"""
    return config.get_api_key(service)

if __name__ == "__main__":
    # Test configuration loading
    print("=" * 60)
    print("  CyberSecToolKit - Configuration Test")
    print("=" * 60)
    print()

    print("[*] Testing configuration loading...")
    print(f"  Groq enabled: {config.is_enabled('groq')}")
    print(f"  VirusTotal enabled: {config.is_enabled('virustotal')}")
    print(f"  Web port: {config.get('web.port')}")
    print(f"  Log directory: {config.get('logging.log_dir')}")
    print(f"  Allowed targets: {len(config.get_allowed_targets())}")

    print()
    print("[*] API Keys Status:")
    for service in ['groq', 'virustotal', 'abuseipdb', 'shodan']:
        key = config.get_api_key(service)
        status = "✓ Configured" if key and key != f"your_{service}_api_key_here" else "✗ Not configured"
        enabled = "Enabled" if config.is_enabled(service) else "Disabled"
        print(f"  {service.capitalize()}: {status} ({enabled})")

    print()
    print("=" * 60)
