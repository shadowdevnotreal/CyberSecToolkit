#!/usr/bin/env python3
"""
CyberSecToolKit - Password Cracking & Hash Analysis
Educational password security testing tool for authorized penetration testing

AUTHORIZED USE ONLY - Requires explicit written authorization
Educational demonstration of password security weaknesses
"""

import sys
import os
import hashlib
import time
from pathlib import Path

# Add scripts to path
sys.path.insert(0, os.path.dirname(__file__))
from logging_utils import setup_logger
from authorization_service import get_auth_service
from config import config

# Setup logging
logger = setup_logger(__name__, 'password_cracking.log')

# Common weak passwords for demonstration
COMMON_PASSWORDS = [
    'password', '123456', '12345678', 'qwerty', 'abc123',
    'monkey', '1234567', 'letmein', 'trustno1', 'dragon',
    'baseball', '111111', 'iloveyou', 'master', 'sunshine',
    'ashley', 'bailey', 'passw0rd', 'shadow', '123123',
    'admin', 'welcome', 'login', 'password123', 'root'
]

def hash_password(password, algorithm='md5'):
    """
    Hash a password using specified algorithm.

    Args:
        password: Plain text password
        algorithm: Hashing algorithm (md5, sha1, sha256, sha512)

    Returns:
        Hexadecimal hash string
    """
    if algorithm == 'md5':
        return hashlib.md5(password.encode()).hexdigest()
    elif algorithm == 'sha1':
        return hashlib.sha1(password.encode()).hexdigest()
    elif algorithm == 'sha256':
        return hashlib.sha256(password.encode()).hexdigest()
    elif algorithm == 'sha512':
        return hashlib.sha512(password.encode()).hexdigest()
    else:
        raise ValueError(f"Unsupported algorithm: {algorithm}")

def crack_hash_dictionary(target_hash, algorithm='md5', wordlist=None):
    """
    Dictionary attack against a password hash.

    Uses common passwords or custom wordlist to attempt hash cracking.
    Educational demonstration of dictionary attack methodology.

    Note: This function performs offensive security testing and should
    only be called after proper authorization checks have been performed.

    Args:
        target_hash: Hash to crack
        algorithm: Hashing algorithm used
        wordlist: Optional custom wordlist file path

    Returns:
        dict: Results containing cracked password or failure status
    """
    logger.info(f"Starting dictionary attack on {algorithm.upper()} hash")
    logger.info(f"Target hash: {target_hash[:16]}...")

    start_time = time.time()
    attempts = 0

    # Use custom wordlist or common passwords
    if wordlist and os.path.exists(wordlist):
        logger.info(f"Using wordlist: {wordlist}")
        with open(wordlist, 'r', encoding='utf-8', errors='ignore') as f:
            passwords = [line.strip() for line in f if line.strip()]
    else:
        logger.info("Using built-in common passwords list")
        passwords = COMMON_PASSWORDS

    # Attempt to crack
    for password in passwords:
        attempts += 1
        password_hash = hash_password(password, algorithm)

        if password_hash == target_hash:
            elapsed = time.time() - start_time
            logger.info(f"Password cracked: '{password}' ({attempts} attempts, {elapsed:.2f}s)")

            return {
                'success': True,
                'password': password,
                'attempts': attempts,
                'time': elapsed,
                'algorithm': algorithm
            }

        if attempts % 1000 == 0:
            logger.info(f"Tested {attempts} passwords...")

    elapsed = time.time() - start_time
    logger.warning(f"Password not found after {attempts} attempts ({elapsed:.2f}s)")

    return {
        'success': False,
        'attempts': attempts,
        'time': elapsed,
        'algorithm': algorithm,
        'message': 'Password not in dictionary'
    }

def analyze_password_strength(password):
    """
    Analyze password strength and provide security recommendations.

    This is a passive analysis function that doesn't require authorization
    as it doesn't perform any offensive operations.

    Args:
        password: Password to analyze

    Returns:
        dict: Analysis results with strength score and recommendations
    """
    logger.info("Analyzing password strength")

    score = 0
    issues = []
    recommendations = []

    # Length check
    length = len(password)
    if length < 8:
        issues.append("Password too short (< 8 characters)")
        recommendations.append("Use at least 12 characters")
    elif length >= 12:
        score += 2
    else:
        score += 1

    # Character variety
    has_lowercase = any(c.islower() for c in password)
    has_uppercase = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(not c.isalnum() for c in password)

    if has_lowercase:
        score += 1
    else:
        issues.append("No lowercase letters")
        recommendations.append("Add lowercase letters")

    if has_uppercase:
        score += 1
    else:
        issues.append("No uppercase letters")
        recommendations.append("Add uppercase letters")

    if has_digit:
        score += 1
    else:
        issues.append("No numbers")
        recommendations.append("Add numbers")

    if has_special:
        score += 2
    else:
        issues.append("No special characters")
        recommendations.append("Add special characters (!@#$%^&*)")

    # Common password check
    if password.lower() in [p.lower() for p in COMMON_PASSWORDS]:
        score = 0  # Override score
        issues.append("Password is commonly used")
        recommendations.append("Use a unique, non-dictionary password")

    # Sequential/repeated characters
    if any(password[i:i+3].lower() in '0123456789abcdefghijklmnopqrstuvwxyz' for i in range(len(password)-2)):
        issues.append("Contains sequential characters")
        recommendations.append("Avoid sequential patterns")

    # Determine strength
    if score >= 7:
        strength = "STRONG"
        color = "green"
    elif score >= 4:
        strength = "MODERATE"
        color = "yellow"
    else:
        strength = "WEAK"
        color = "red"

    logger.info(f"Password strength: {strength} (score: {score}/8)")

    return {
        'password_length': length,
        'strength': strength,
        'score': score,
        'max_score': 8,
        'color': color,
        'issues': issues,
        'recommendations': recommendations,
        'has_lowercase': has_lowercase,
        'has_uppercase': has_uppercase,
        'has_digit': has_digit,
        'has_special': has_special
    }

def generate_password_hashes(password):
    """
    Generate hashes for a password using multiple algorithms.

    Educational demonstration of different hashing algorithms.

    Args:
        password: Password to hash

    Returns:
        dict: Hash values for different algorithms
    """
    logger.info("Generating password hashes")

    return {
        'password': password,
        'md5': hashlib.md5(password.encode()).hexdigest(),
        'sha1': hashlib.sha1(password.encode()).hexdigest(),
        'sha256': hashlib.sha256(password.encode()).hexdigest(),
        'sha512': hashlib.sha512(password.encode()).hexdigest()
    }

def main():
    """Main function for password cracking tool"""
    logger.info("=" * 70)
    logger.info("  CyberSecToolKit - Password Cracking & Analysis")
    logger.info("=" * 70)
    logger.info("AUTHORIZED USE ONLY")
    logger.info("")

    # Check authorization
    auth_service = get_auth_service()
    if not auth_service.is_target_authorized('localhost'):
        logger.error("Not authorized for this operation")
        logger.error("Add 'localhost' to allowed targets in config.yaml")
        return 1

    # Demo 1: Password strength analysis
    logger.info("\n[Demo 1] Password Strength Analysis")
    logger.info("-" * 70)

    test_passwords = [
        ('password', 'WEAK - Common password'),
        ('P@ssw0rd', 'WEAK - Common with substitutions'),
        ('MyS3cur3P@ss!', 'STRONG - Good example')
    ]

    for pwd, expected in test_passwords:
        result = analyze_password_strength(pwd)
        logger.info(f"Password: {pwd}")
        logger.info(f"  Strength: {result['strength']} (Expected: {expected})")
        logger.info(f"  Score: {result['score']}/8")
        if result['recommendations']:
            logger.info(f"  Recommendations: {', '.join(result['recommendations'][:2])}")
        logger.info("")

    # Demo 2: Hash generation
    logger.info("\n[Demo 2] Password Hash Generation")
    logger.info("-" * 70)

    demo_password = "SecurePassword123!"
    hashes = generate_password_hashes(demo_password)

    logger.info(f"Password: {demo_password}")
    logger.info(f"MD5:    {hashes['md5']}")
    logger.info(f"SHA1:   {hashes['sha1']}")
    logger.info(f"SHA256: {hashes['sha256']}")
    logger.info(f"SHA512: {hashes['sha512'][:64]}...")
    logger.info("")

    # Demo 3: Dictionary attack
    logger.info("\n[Demo 3] Dictionary Attack Demonstration")
    logger.info("-" * 70)
    logger.info("Attempting to crack weak password hash...")

    # Create hash of a weak password
    weak_password = "password"
    target_hash = hash_password(weak_password, 'md5')

    logger.info(f"Target MD5 hash: {target_hash}")

    result = crack_hash_dictionary(target_hash, algorithm='md5')

    if result['success']:
        logger.info(f"✓ CRACKED: Password is '{result['password']}'")
        logger.info(f"  Attempts: {result['attempts']}")
        logger.info(f"  Time: {result['time']:.2f} seconds")
    else:
        logger.info("✗ Password not cracked")

    logger.info("")
    logger.info("=" * 70)
    logger.info("Password Security Best Practices:")
    logger.info("  1. Use at least 12 characters")
    logger.info("  2. Include uppercase, lowercase, numbers, and symbols")
    logger.info("  3. Avoid dictionary words and common patterns")
    logger.info("  4. Use unique passwords for each service")
    logger.info("  5. Consider using a password manager")
    logger.info("  6. Enable multi-factor authentication (MFA)")
    logger.info("=" * 70)

    return 0

if __name__ == '__main__':
    sys.exit(main())
