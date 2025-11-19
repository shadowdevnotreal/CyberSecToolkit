"""
CyberSecToolKit - Centralized Logging Utility

Provides standardized logging configuration for all scripts.
Ensures consistent log formatting, rotation, and output across the toolkit.

Usage:
    from logging_utils import setup_logger

    logger = setup_logger(__name__, 'my_script.log')
    logger.info("Operation starting")
    logger.error("Something went wrong", exc_info=True)

Author: CyberSecToolkit Team
License: MIT
"""

import logging
import sys
from pathlib import Path
from logging.handlers import RotatingFileHandler
from typing import Optional


def setup_logger(
    name: str,
    log_file: Optional[str] = None,
    level: int = logging.INFO,
    console: bool = True,
    file_logs: bool = True,
    max_bytes: int = 10*1024*1024,  # 10MB
    backup_count: int = 5
) -> logging.Logger:
    """
    Setup standardized logger for CyberSecToolKit scripts.

    Creates a logger with consistent formatting for both console and file output.
    File logs are automatically rotated when they reach max_bytes size.

    Args:
        name: Logger name (typically __name__ from calling module)
        log_file: Optional log file name (saved to ./logs/ directory)
        level: Logging level (default: INFO)
              Use logging.DEBUG, logging.INFO, logging.WARNING, logging.ERROR, logging.CRITICAL
        console: Enable console output (default: True)
        file_logs: Enable file logging (default: True)
        max_bytes: Maximum log file size before rotation (default: 10MB)
        backup_count: Number of rotated log files to keep (default: 5)

    Returns:
        Configured logger instance ready for use

    Example:
        >>> logger = setup_logger(__name__, 'scanner.log')
        >>> logger.info("Scan started")
        [INFO] Scan started

        >>> logger.error("Connection failed", exc_info=True)
        [ERROR] Connection failed
        Traceback (most recent call last):
          ...
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Prevent duplicate handlers if logger already configured
    if logger.handlers:
        return logger

    # Console handler - Colored output for better readability
    if console:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(level)

        # Simple format for console (no timestamp for cleaner output)
        console_format = logging.Formatter(
            '[%(levelname)s] %(message)s'
        )
        console_handler.setFormatter(console_format)
        logger.addHandler(console_handler)

    # File handler with rotation - Detailed format for debugging
    if file_logs and log_file:
        # Ensure logs directory exists
        log_dir = Path('./logs')
        log_dir.mkdir(exist_ok=True)

        log_path = log_dir / log_file

        # Rotating file handler prevents disk space issues
        file_handler = RotatingFileHandler(
            log_path,
            maxBytes=max_bytes,
            backupCount=backup_count,
            encoding='utf-8'
        )
        file_handler.setLevel(level)

        # Detailed format for file logs (includes timestamp and module name)
        file_format = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_format)
        logger.addHandler(file_handler)

    return logger


def get_security_logger(script_name: str) -> logging.Logger:
    """
    Get a logger specifically for security-related events.

    Security logs are always written to security.log for audit trails.
    Uses WARNING level by default to capture only significant events.

    Args:
        script_name: Name of the script/module making security logs

    Returns:
        Logger configured for security events

    Example:
        >>> sec_logger = get_security_logger('sql_injection_test')
        >>> sec_logger.warning("SQL injection attempt detected on target")
    """
    return setup_logger(
        f'security.{script_name}',
        log_file='security.log',
        level=logging.WARNING,
        console=False,  # Security logs go to file only
        file_logs=True
    )


def log_security_event(logger: logging.Logger, event_type: str, details: dict):
    """
    Log a security event with standardized formatting.

    Formats security events consistently for easier parsing and analysis.
    Useful for SIEM integration and security audits.

    Args:
        logger: Logger instance to use
        event_type: Type of security event (e.g., 'scan_started', 'vuln_found')
        details: Dictionary of event details

    Example:
        >>> logger = setup_logger(__name__, 'scanner.log')
        >>> log_security_event(logger, 'vulnerability_detected', {
        ...     'target': '192.168.1.100',
        ...     'severity': 'HIGH',
        ...     'cve': 'CVE-2024-1234'
        ... })
    """
    event_str = f"SECURITY_EVENT: {event_type} | " + " | ".join(
        f"{k}={v}" for k, v in details.items()
    )
    logger.warning(event_str)


# Testing and example usage
if __name__ == '__main__':
    print("=" * 70)
    print("  CyberSecToolKit - Logging Utility Test")
    print("=" * 70)

    # Test 1: Basic logger
    print("\n[Test 1] Basic logger with console and file output")
    logger = setup_logger('test_logger', 'test.log')
    logger.debug("This is a debug message (won't show at INFO level)")
    logger.info("This is an info message")
    logger.warning("This is a warning message")
    logger.error("This is an error message")

    # Test 2: Security logger
    print("\n[Test 2] Security event logger")
    sec_logger = get_security_logger('test_security')
    log_security_event(sec_logger, 'scan_started', {
        'target': '192.168.1.100',
        'scan_type': 'nmap',
        'user': 'admin'
    })

    # Test 3: Exception logging
    print("\n[Test 3] Exception logging with traceback")
    try:
        result = 1 / 0
    except ZeroDivisionError as e:
        logger.error("Division error occurred", exc_info=True)

    print("\n✓ Tests complete! Check ./logs/test.log and ./logs/security.log")
    print("=" * 70)
