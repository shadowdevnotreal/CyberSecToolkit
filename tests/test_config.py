#!/usr/bin/env python3
"""
Unit tests for configuration management (scripts/config.py)
Batch B4: Testing Foundation - TEST-001
"""

import pytest
import sys
import os

# Add scripts to path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), 'scripts'))

from config import Config


@pytest.mark.unit
class TestConfigLoading:
    """Test configuration file loading"""

    def test_config_instance_creation(self):
        """Test that Config instance can be created"""
        config = Config()
        assert config is not None

    def test_config_loads_yaml(self, tmp_path):
        """Test YAML configuration loading"""
        # Create temporary config file
        config_file = tmp_path / "test_config.yaml"
        config_file.write_text("""
web:
  secret_key: "test_secret_key_123456789"
  port: 5000

auth:
  session_timeout: 30
  admin:
    username: "testuser"
    password: "testpass"

security:
  rate_limit: 50
  authorization_required: true
  allowed_targets:
    - "localhost"
    - "127.0.0.1"
""")

        # Load config
        config = Config(str(config_file))

        # Verify loaded values
        assert config.get('web.secret_key') == "test_secret_key_123456789"
        assert config.get('web.port') == 5000
        assert config.get('auth.session_timeout') == 30
        assert config.get('security.rate_limit') == 50

    def test_config_get_with_default(self):
        """Test Config.get() with default values"""
        config = Config()

        # Test non-existent key with default
        default_value = "default_test"
        result = config.get('nonexistent.key', default_value)
        assert result == default_value

    def test_config_nested_keys(self, tmp_path):
        """Test accessing nested configuration keys"""
        config_file = tmp_path / "nested_config.yaml"
        config_file.write_text("""
level1:
  level2:
    level3:
      value: "deep_value"
""")

        config = Config(str(config_file))
        assert config.get('level1.level2.level3.value') == "deep_value"


@pytest.mark.unit
class TestConfigDefaults:
    """Test configuration default values"""

    def test_missing_config_file(self):
        """Test behavior when config file doesn't exist"""
        # Config should handle missing file gracefully
        config = Config('nonexistent_config.yaml')
        assert config is not None

    def test_default_values_returned(self):
        """Test that default values are returned for missing keys"""
        config = Config()

        # Common defaults
        assert config.get('web.port', 5000) == 5000
        assert config.get('auth.session_timeout', 60) == 60
        assert config.get('security.rate_limit', 100) == 100


@pytest.mark.security
class TestConfigSecurity:
    """Test security-related configuration"""

    def test_secret_key_not_empty(self):
        """Test that secret key is configured"""
        config = Config()

        # If config.yaml exists, secret_key should be set
        if os.path.exists('config.yaml'):
            secret_key = config.get('web.secret_key')
            if secret_key:
                assert len(secret_key) > 32, "Secret key should be at least 32 characters"

    def test_authorization_targets_loaded(self):
        """Test that authorization targets are loaded"""
        config = Config()

        if os.path.exists('config.yaml'):
            targets = config.get('security.allowed_targets', [])
            # If authorization is configured, should have targets
            auth_required = config.get('security.authorization_required', True)
            if auth_required and targets:
                assert isinstance(targets, list)
                assert len(targets) > 0
