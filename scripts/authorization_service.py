#!/usr/bin/env python3
"""
CyberSecToolKit - Centralized Authorization Service
Validates and authorizes all offensive security operations
"""

import os
import sys
import json
import datetime
import ipaddress
from pathlib import Path
from functools import wraps

# Add scripts to path
sys.path.insert(0, str(Path(__file__).parent))
from config import config
from logging_utils import setup_logger

# Setup logging
logger = setup_logger(__name__, 'authorization.log')

class AuthorizationService:
    """Centralized authorization for offensive security operations"""

    def __init__(self):
        self.allowed_targets = config.get('security.allowed_targets', [])
        self.authorization_required = config.get('security.authorization_required', True)
        self.audit_log = Path('./logs/authorization_audit.log')
        self.audit_log.parent.mkdir(parents=True, exist_ok=True)

    def is_target_authorized(self, target):
        """Check if target is in authorized list"""
        # Check exact match
        if target in self.allowed_targets:
            return True

        # Check if target IP is in allowed CIDR ranges
        try:
            target_ip = ipaddress.ip_address(target)
            for allowed in self.allowed_targets:
                try:
                    # Check if it's a CIDR range
                    if '/' in allowed:
                        network = ipaddress.ip_network(allowed, strict=False)
                        if target_ip in network:
                            return True
                except (ValueError, TypeError) as e:
                    # Invalid CIDR notation or IP format - skip this entry
                    logger.debug(f"Invalid CIDR/IP format '{allowed}': {e}")
                    continue
        except (ValueError, TypeError) as e:
            # Target is not a valid IP address - might be hostname
            logger.debug(f"Target '{target}' is not a valid IP address: {e}")

        return False

    def log_authorization_attempt(self, user, operation, target, authorized, reason=""):
        """Log all authorization attempts for audit trail"""
        timestamp = datetime.datetime.now().isoformat()
        log_entry = {
            'timestamp': timestamp,
            'user': user,
            'operation': operation,
            'target': target,
            'authorized': authorized,
            'reason': reason
        }

        with open(self.audit_log, 'a') as f:
            f.write(json.dumps(log_entry) + '\n')

    def authorize_operation(self, user, operation, target):
        """
        Authorize an offensive security operation

        Args:
            user: Username performing the operation
            operation: Type of operation (reconnaissance, vulnerability_scan, etc.)
            target: Target IP/domain to test

        Returns:
            tuple: (authorized: bool, message: str)
        """
        # Check if authorization is required
        if not self.authorization_required:
            self.log_authorization_attempt(user, operation, target, True, "Authorization disabled in config")
            return True, "Authorization check disabled (not recommended)"

        # Check if target is in allowed list
        if not self.is_target_authorized(target):
            message = f"Target '{target}' is not in authorized targets list"
            self.log_authorization_attempt(user, operation, target, False, message)
            return False, message

        # Log successful authorization
        message = f"Target '{target}' authorized for {operation}"
        self.log_authorization_attempt(user, operation, target, True, message)
        return True, message

    def get_authorized_targets(self):
        """Return list of authorized targets"""
        return self.allowed_targets.copy()

    def add_authorized_target(self, target, user="system"):
        """Add a target to authorized list (runtime only, not persisted)"""
        if target not in self.allowed_targets:
            self.allowed_targets.append(target)
            self.log_authorization_attempt(user, "add_target", target, True, "Target added at runtime")
            return True
        return False

    def remove_authorized_target(self, target, user="system"):
        """Remove a target from authorized list (runtime only)"""
        if target in self.allowed_targets:
            self.allowed_targets.remove(target)
            self.log_authorization_attempt(user, "remove_target", target, True, "Target removed at runtime")
            return True
        return False

# Global authorization service instance
_auth_service = None

def get_auth_service():
    """Get or create authorization service instance"""
    global _auth_service
    if _auth_service is None:
        _auth_service = AuthorizationService()
    return _auth_service

def require_authorization(operation):
    """
    Decorator to require authorization for offensive security operations

    Usage:
        @require_authorization('reconnaissance')
        def run_scan(target):
            # Your scan code here
            pass
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Extract target from args or kwargs
            target = kwargs.get('target') or (args[0] if args else None)

            if not target:
                return {
                    'error': 'No target specified',
                    'authorized': False
                }

            # Get authorization service
            auth = get_auth_service()

            # Check authorization
            authorized, message = auth.authorize_operation(
                user=os.environ.get('USER', 'unknown'),
                operation=operation,
                target=target
            )

            if not authorized:
                return {
                    'error': f'AUTHORIZATION DENIED: {message}',
                    'authorized': False,
                    'target': target
                }

            # Execute function if authorized
            return func(*args, **kwargs)

        return wrapper
    return decorator

# Convenience functions
def is_authorized(target):
    """Quick check if target is authorized"""
    auth = get_auth_service()
    return auth.is_target_authorized(target)

def check_authorization(user, operation, target):
    """Check authorization and return result"""
    auth = get_auth_service()
    return auth.authorize_operation(user, operation, target)

def get_authorized_targets_list():
    """Get list of authorized targets"""
    auth = get_auth_service()
    return auth.get_authorized_targets()

if __name__ == '__main__':
    # Test the authorization service
    print("=" * 80)
    print("  CyberSecToolKit - Authorization Service Test")
    print("=" * 80)
    print()

    auth = get_auth_service()

    print(f"[*] Authorization required: {auth.authorization_required}")
    print(f"[*] Authorized targets: {len(auth.allowed_targets)}")
    print()

    # Display authorized targets
    if auth.allowed_targets:
        print("Authorized targets:")
        for target in auth.allowed_targets:
            print(f"  • {target}")
        print()

    # Test some authorizations
    test_cases = [
        ('testuser', 'reconnaissance', 'localhost'),
        ('testuser', 'vulnerability_scan', 'unauthorized.target.com'),
        ('testuser', 'penetration_test', '127.0.0.1'),
    ]

    print("Test cases:")
    for user, operation, target in test_cases:
        authorized, message = auth.authorize_operation(user, operation, target)
        status = "✓ AUTHORIZED" if authorized else "✗ DENIED"
        print(f"  {status}: {user} -> {operation} -> {target}")
        print(f"    {message}")

    print()
    print(f"[*] Audit log: {auth.audit_log}")
    print()
    print("=" * 80)
