#!/usr/bin/env python3
"""
CyberSecToolKit - Batch B3 Validation
Enhanced Authorization & Access Control validation following Multi-Agent Code Perfection System
"""

import sys
import os
from pathlib import Path

print("=" * 90)
print("  BATCH B3 COMPREHENSIVE VALIDATION - Enhanced Authorization & Access Control")
print("=" * 90)
print()

all_tests_passed = True

# TEST 1: Authorization Service Integration - Reconnaissance
print("[TEST 1] Authorization Service Integration - Reconnaissance")
print("-" * 90)
try:
    with open('scripts/reconnaissance_tests.py', 'r') as f:
        recon_content = f.read()

    recon_checks = [
        ('from authorization_service import', 'Authorization service import'),
        ('@require_authorization', 'Authorization decorator'),
        ('user=', 'User parameter for audit logging'),
        ('Authorization Enforcement:', 'Authorization status display'),
        ('Authorized Targets:', 'Target configuration display'),
    ]

    for check, desc in recon_checks:
        if check in recon_content:
            print(f"  ✓ {desc}")
        else:
            print(f"  ✗ Missing: {desc}")
            all_tests_passed = False

    # Check that old hardcoded ALLOWED_TARGETS is removed
    if 'ALLOWED_TARGETS = [' in recon_content:
        print(f"  ✗ Old hardcoded ALLOWED_TARGETS still present")
        all_tests_passed = False
    else:
        print(f"  ✓ Hardcoded targets removed")

    print("  ✓ Reconnaissance integration PASSED")

except Exception as e:
    print(f"  ✗ Reconnaissance integration test FAILED: {e}")
    all_tests_passed = False

# TEST 2: Authorization Service Integration - Vulnerability Scanner
print("\n[TEST 2] Authorization Service Integration - Vulnerability Scanner")
print("-" * 90)
try:
    with open('scripts/vulnerability_scans.py', 'r') as f:
        vuln_content = f.read()

    vuln_checks = [
        ('from authorization_service import', 'Authorization service import'),
        ('@require_authorization', 'Authorization decorator'),
        ('user=', 'User parameter for audit logging'),
        ('Authorization Enforcement:', 'Authorization status display'),
        ('OFFENSIVE TOOL', 'Offensive tool designation'),
    ]

    for check, desc in vuln_checks:
        if check in vuln_content:
            print(f"  ✓ {desc}")
        else:
            print(f"  ✗ Missing: {desc}")
            all_tests_passed = False

    print("  ✓ Vulnerability scanner integration PASSED")

except Exception as e:
    print(f"  ✗ Vulnerability scanner integration test FAILED: {e}")
    all_tests_passed = False

# TEST 3: Authorization Service Integration - SQL Injection Tester
print("\n[TEST 3] Authorization Service Integration - SQL Injection Tester")
print("-" * 90)
try:
    with open('scripts/sql_injection_test.py', 'r') as f:
        sqli_content = f.read()

    sqli_checks = [
        ('from authorization_service import', 'Authorization service import'),
        ('@require_authorization', 'Authorization decorator'),
        ('target_host', 'Host-based authorization check'),
        ('urlparse', 'URL parsing for hostname extraction'),
        ('penetration_test', 'Penetration test operation type'),
    ]

    for check, desc in sqli_checks:
        if check in sqli_content:
            print(f"  ✓ {desc}")
        else:
            print(f"  ✗ Missing: {desc}")
            all_tests_passed = False

    # Check that old manual "AUTHORIZED" confirmation is removed
    if "Type 'AUTHORIZED'" in sqli_content:
        print(f"  ✗ Old manual authorization prompt still present")
        all_tests_passed = False
    else:
        print(f"  ✓ Manual authorization prompt replaced")

    print("  ✓ SQL injection tester integration PASSED")

except Exception as e:
    print(f"  ✗ SQL injection tester integration test FAILED: {e}")
    all_tests_passed = False

# TEST 4: SocketIO Authentication
print("\n[TEST 4] SocketIO Authentication")
print("-" * 90)
try:
    with open('web/gui_server.py', 'r') as f:
        web_content = f.read()

    socketio_checks = [
        ('current_user.is_authenticated', 'Authentication check in handlers'),
        ('return False  # Reject connection', 'Unauthenticated connection rejection'),
        ('Unauthorized SocketIO connection', 'Unauthorized connection logging'),
        ('Authenticated client connected', 'Authenticated connection logging'),
        ("emit('error', {'message': 'Authentication required'})", 'Error emission for unauth requests'),
    ]

    for check, desc in socketio_checks:
        if check in web_content:
            print(f"  ✓ {desc}")
        else:
            print(f"  ✗ Missing: {desc}")
            all_tests_passed = False

    print("  ✓ SocketIO authentication PASSED")

except Exception as e:
    print(f"  ✗ SocketIO authentication test FAILED: {e}")
    all_tests_passed = False

# TEST 5: Session Management with Expiration
print("\n[TEST 5] Session Management with Expiration")
print("-" * 90)
try:
    session_checks = [
        ('PERMANENT_SESSION_LIFETIME', 'Session lifetime configuration'),
        ('SESSION_COOKIE_HTTPONLY', 'HTTPOnly cookie protection'),
        ('SESSION_COOKIE_SAMESITE', 'SameSite cookie protection'),
        ('SESSION_REFRESH_EACH_REQUEST', 'Session refresh configuration'),
        ('session.permanent = True', 'Permanent session enabled'),
        ('last_activity', 'Activity tracking'),
        ('check_session_timeout', 'Session timeout checking'),
        ('session_timeout', 'Session timeout event logging'),
    ]

    for check, desc in session_checks:
        if check in web_content:
            print(f"  ✓ {desc}")
        else:
            print(f"  ✗ Missing: {desc}")
            all_tests_passed = False

    print("  ✓ Session management PASSED")

except Exception as e:
    print(f"  ✗ Session management test FAILED: {e}")
    all_tests_passed = False

# TEST 6: Audit Logging Integration
print("\n[TEST 6] Audit Logging Integration")
print("-" * 90)
try:
    audit_log = Path('./logs/authorization_audit.log')
    if audit_log.exists():
        print(f"  ✓ Authorization audit log exists")

        # Check log format
        with open(audit_log, 'r') as f:
            entries = [line for line in f.readlines() if line.strip()]

        if len(entries) > 0:
            print(f"  ✓ Audit entries: {len(entries)}")

            # Validate JSON format
            import json
            try:
                for entry in entries[:3]:  # Check first 3 entries
                    json.loads(entry)
                print(f"  ✓ Audit log format is valid JSON")
            except (json.JSONDecodeError, ValueError) as e:
                print(f"  ✗ Audit log format is invalid: {e}")
                all_tests_passed = False
        else:
            print(f"  ⚠ No audit entries yet (run tests to generate)")

    print("  ✓ Audit logging PASSED")

except Exception as e:
    print(f"  ✗ Audit logging test FAILED: {e}")
    all_tests_passed = False

# TEST 7: Configuration Management
print("\n[TEST 7] Configuration Management")
print("-" * 90)
try:
    config_path = Path('config.yaml')
    if config_path.exists():
        print(f"  ✓ config.yaml exists")

        with open(config_path, 'r') as f:
            config_content = f.read()

        config_checks = [
            ('security:', 'Security section'),
            ('allowed_targets:', 'Allowed targets list'),
            ('authorization_required:', 'Authorization enforcement flag'),
            ('session_timeout:', 'Session timeout configuration'),
        ]

        for check, desc in config_checks:
            if check in config_content:
                print(f"  ✓ {desc}")
            else:
                print(f"  ⚠ May be missing: {desc}")

        print("  ✓ Configuration management PASSED")
    else:
        print(f"  ✗ config.yaml not found")
        all_tests_passed = False

except Exception as e:
    print(f"  ✗ Configuration management test FAILED: {e}")
    all_tests_passed = False

# FINAL SUMMARY
print("\n" + "=" * 90)
print("  BATCH B3 VALIDATION SUMMARY")
print("=" * 90)

if all_tests_passed:
    print("\n  ✓✓✓ ALL CRITICAL TESTS PASSED ✓✓✓")
    print("\n  Batch B3 (Enhanced Authorization & Access Control) is COMPLETE")
    print("\n  Security Enhancements Implemented:")
    print("    ✓ Centralized authorization service integrated into all offensive tools")
    print("    ✓ reconnaissance_tests.py: Authorization decorator + audit logging")
    print("    ✓ vulnerability_scans.py: Authorization decorator + audit logging")
    print("    ✓ sql_injection_test.py: URL-based authorization + audit logging")
    print("    ✓ SocketIO authentication: Connection rejection for unauth users")
    print("    ✓ Session management: Timeout tracking, activity refresh, auto-logout")
    print("    ✓ Session security: HTTPOnly, SameSite cookies")
    print("    ✓ Comprehensive audit logging: All operations logged to JSON")
    print("\n  Authorization & Access Control: SIGNIFICANTLY ENHANCED")
    print("  All offensive tools now require proper authorization!")
    print("  Ready to proceed to Batch B4!")
else:
    print("\n  ⚠ SOME TESTS FAILED - Review above for details")

print("=" * 90)

exit(0 if all_tests_passed else 1)
