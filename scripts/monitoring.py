#!/usr/bin/env python3
"""
Security Monitoring and Logging System
Tracks tool usage for educational deployment
"""
import logging
import json
import time
from datetime import datetime
import os

class SecurityMonitor:
    def __init__(self, log_dir='./logs'):
        self.log_dir = log_dir
        os.makedirs(log_dir, exist_ok=True)

        # Setup different log files
        self.setup_loggers()

    def setup_loggers(self):
        # Security events logger
        self.security_logger = logging.getLogger('security')
        security_handler = logging.FileHandler(f'{self.log_dir}/security.log')
        security_formatter = logging.Formatter('%(asctime)s - SECURITY - %(message)s')
        security_handler.setFormatter(security_formatter)
        self.security_logger.addHandler(security_handler)
        self.security_logger.setLevel(logging.INFO)

        # User activity logger
        self.activity_logger = logging.getLogger('activity')
        activity_handler = logging.FileHandler(f'{self.log_dir}/user_activity.log')
        activity_formatter = logging.Formatter('%(asctime)s - ACTIVITY - %(message)s')
        activity_handler.setFormatter(activity_formatter)
        self.activity_logger.addHandler(activity_handler)
        self.activity_logger.setLevel(logging.INFO)

        # Tool usage logger
        self.usage_logger = logging.getLogger('usage')
        usage_handler = logging.FileHandler(f'{self.log_dir}/tool_usage.log')
        usage_formatter = logging.Formatter('%(asctime)s - USAGE - %(message)s')
        usage_handler.setFormatter(usage_formatter)
        self.usage_logger.addHandler(usage_handler)
        self.usage_logger.setLevel(logging.INFO)

    def log_security_event(self, user_id, event_type, details):
        """Log security-related events"""
        event = {
            'user_id': user_id,
            'event_type': event_type,
            'details': details,
            'timestamp': datetime.now().isoformat(),
            'severity': self.get_severity(event_type)
        }
        self.security_logger.info(json.dumps(event))

        # Alert on high-severity events
        if event['severity'] == 'HIGH':
            self.send_alert(event)

    def log_tool_usage(self, user_id, tool_name, target, parameters):
        """Log tool usage for auditing"""
        usage_event = {
            'user_id': user_id,
            'tool_name': tool_name,
            'target': target,
            'parameters': parameters,
            'timestamp': datetime.now().isoformat()
        }
        self.usage_logger.info(json.dumps(usage_event))

    def log_user_activity(self, user_id, action, resource):
        """Log general user activity"""
        activity = {
            'user_id': user_id,
            'action': action,
            'resource': resource,
            'timestamp': datetime.now().isoformat()
        }
        self.activity_logger.info(json.dumps(activity))

    def get_severity(self, event_type):
        """Determine event severity"""
        high_severity_events = [
            'unauthorized_access_attempt',
            'privilege_escalation_attempt',
            'malicious_scan_detected',
            'ddos_attack_initiated',
            'sql_injection_detected',
            'failed_auth_threshold_exceeded'
        ]

        medium_severity_events = [
            'multiple_failed_logins',
            'unauthorized_tool_access',
            'scan_unauthorized_target'
        ]

        if event_type in high_severity_events:
            return 'HIGH'
        elif event_type in medium_severity_events:
            return 'MEDIUM'
        return 'LOW'

    def send_alert(self, event):
        """Send alerts for high-severity events"""
        # Print alert to console
        print(f"\n[!] SECURITY ALERT: {event['event_type']} by {event['user_id']}")
        print(f"[!] Details: {event['details']}")
        print(f"[!] Time: {event['timestamp']}\n")

        # Write to alert log
        with open(f'{self.log_dir}/alerts.log', 'a') as f:
            f.write(f"{datetime.now().isoformat()} - ALERT - {json.dumps(event)}\n")

    def get_user_activity_summary(self, user_id, hours=24):
        """Get summary of user activity for the last N hours"""
        summary = {
            'user_id': user_id,
            'total_actions': 0,
            'tools_used': [],
            'targets': [],
            'last_activity': None
        }

        try:
            with open(f'{self.log_dir}/tool_usage.log', 'r') as f:
                for line in f:
                    try:
                        if 'USAGE' in line:
                            data = json.loads(line.split('USAGE - ')[1])
                            if data['user_id'] == user_id:
                                summary['total_actions'] += 1
                                if data['tool_name'] not in summary['tools_used']:
                                    summary['tools_used'].append(data['tool_name'])
                                if data['target'] not in summary['targets']:
                                    summary['targets'].append(data['target'])
                                summary['last_activity'] = data['timestamp']
                    except (json.JSONDecodeError, KeyError, IndexError):
                        continue
        except FileNotFoundError:
            pass

        return summary

# Global monitor instance
monitor = SecurityMonitor()

# Convenience functions
def log_security_event(user_id, event_type, details):
    """Convenience function for logging security events"""
    monitor.log_security_event(user_id, event_type, details)

def log_tool_usage(user_id, tool_name, target, parameters=None):
    """Convenience function for logging tool usage"""
    if parameters is None:
        parameters = {}
    monitor.log_tool_usage(user_id, tool_name, target, parameters)

def log_user_activity(user_id, action, resource):
    """Convenience function for logging user activity"""
    monitor.log_user_activity(user_id, action, resource)

if __name__ == "__main__":
    # Example usage
    print("Security Monitoring System - Test Mode")

    # Test logging
    log_security_event('student1', 'login_success', 'Web interface login')
    log_tool_usage('student1', 'reconnaissance', '192.168.56.101', {'scan_type': 'quick'})
    log_user_activity('student1', 'generate_report', '/logs/reports')

    print("[+] Test logs created in ./logs/")
    print("[+] Check security.log, user_activity.log, and tool_usage.log")

    # Get user summary
    summary = monitor.get_user_activity_summary('student1')
    print(f"\n[+] User Activity Summary: {json.dumps(summary, indent=2)}")
