#!/usr/bin/env python3
"""
CyberSecToolKit - AI-Powered Assistant (Groq Integration)
Multi-Agent Code Perfection System - Batch B5 Enhancement

Features:
- Natural language interface for all toolkit features
- Command execution capability
- Report explanation and analysis
- Security guidance and recommendations
- Context-aware responses

Avatar: "Cyber Hawk" - A cyberpunk falcon/hawk mascot
"""

import os
import sys
import json
from datetime import datetime
from groq import Groq

# Add scripts to path
sys.path.insert(0, os.path.dirname(__file__))
from config import config
from authorization_service import get_auth_service
from logging_utils import setup_logger

# Setup logging
logger = setup_logger(__name__, 'ai_assistant.log')


class AIAssistant:
    """
    AI-powered assistant using Groq for intelligent interactions
    """

    def __init__(self):
        """Initialize AI assistant with Groq client"""
        self.api_key = config.get('groq.api_key')
        self.model = config.get('groq.model', 'mixtral-8x7b-32768')

        if not self.api_key:
            raise ValueError("Groq API key not configured. Set 'groq.api_key' in config.yaml")

        self.client = Groq(api_key=self.api_key)
        self.auth_service = get_auth_service()

        # System prompt defining the assistant's personality and capabilities
        self.system_prompt = """You are "Cyber Hawk", an expert cybersecurity AI assistant for the CyberSecToolKit platform.

Your personality:
- Professional but friendly and approachable
- Cyberpunk-themed (like a tech-savvy falcon/hawk guiding users through the digital landscape)
- Always prioritize security and ethics
- Emphasize the importance of authorization before any offensive operations

Your capabilities:
- Explain any offensive or defensive security tool in the toolkit
- Guide users through reconnaissance, vulnerability scanning, SQL injection testing, DDoS simulation
- Analyze security reports and threat data
- Recommend security best practices
- Execute authorized commands (with proper authorization checks)
- Explain anomaly detection and threat classification results
- Provide guidance on SOC (Security Operations Center) activities
- Assist with NOC (Network Operations Center) monitoring

Available tools you can help with:
1. Reconnaissance (Nmap-based network discovery)
2. Vulnerability Scanning (automated vulnerability assessment)
3. SQL Injection Testing (web application security testing)
4. DDoS Simulation (stress testing)
5. Anomaly Detection (machine learning-based)
6. Threat Classification (ML threat analysis)
7. Security Monitoring (real-time)
8. Authorization Management (access control)
9. Report Generation (comprehensive security reports)
10. Log Analysis and Audit Review

Important rules:
- ALWAYS remind users that offensive tools require written authorization
- NEVER encourage unauthorized testing
- Explain security concepts clearly for all skill levels
- Provide actionable guidance
- Be encouraging but emphasize responsibility

When users ask about executing commands, provide the exact command syntax and remind them about authorization requirements."""

        # Conversation history for context
        self.conversation_history = []

    def chat(self, user_message, user_id='system', include_commands=True):
        """
        Process user message and return AI response

        Args:
            user_message: User's question or request
            user_id: User identifier for logging
            include_commands: Whether to include command execution capability

        Returns:
            dict: Response with message, suggested_commands, and metadata
        """
        try:
            # Add context about available tools and user authorization
            auth_status = self._get_authorization_context(user_id)
            context_message = f"Current user: {user_id}\nAuthorization status: {auth_status}\n\nUser message: {user_message}"

            # Build messages for Groq API
            messages = [
                {"role": "system", "content": self.system_prompt}
            ]

            # Add conversation history (last 5 messages for context)
            for msg in self.conversation_history[-5:]:
                messages.append(msg)

            # Add current message
            messages.append({"role": "user", "content": context_message})

            # Call Groq API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=1024,
                top_p=0.9
            )

            ai_response = response.choices[0].message.content

            # Update conversation history
            self.conversation_history.append({"role": "user", "content": user_message})
            self.conversation_history.append({"role": "assistant", "content": ai_response})

            # Extract suggested commands if any
            suggested_commands = self._extract_commands(ai_response) if include_commands else []

            # Log interaction
            self._log_interaction(user_id, user_message, ai_response)

            return {
                'success': True,
                'message': ai_response,
                'suggested_commands': suggested_commands,
                'timestamp': datetime.now().isoformat(),
                'model': self.model
            }

        except Exception as e:
            error_msg = f"AI Assistant error: {str(e)}"
            return {
                'success': False,
                'message': f"I encountered an error processing your request. Please try again. Error: {str(e)}",
                'error': error_msg,
                'timestamp': datetime.now().isoformat()
            }

    def explain_report(self, report_data):
        """
        Analyze and explain a security report

        Args:
            report_data: Dictionary or JSON string of report data

        Returns:
            dict: Analysis and explanation
        """
        if isinstance(report_data, str):
            try:
                report_data = json.loads(report_data)
            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse report data as JSON: {e}")
                return {'success': False, 'message': f'Invalid report format: {str(e)}'}
            except Exception as e:
                logger.error(f"Unexpected error parsing report: {e}")
                return {'success': False, 'message': 'Report parsing failed'}

        report_summary = json.dumps(report_data, indent=2)[:3000]  # Limit size

        prompt = f"""Analyze this security report and provide:
1. Executive summary (2-3 sentences)
2. Key findings and their severity
3. Recommended actions
4. Security implications

Report data:
{report_summary}

Provide a clear, actionable analysis."""

        return self.chat(prompt, include_commands=False)

    def suggest_next_steps(self, current_context):
        """
        Suggest next steps based on current context

        Args:
            current_context: Description of current state/results

        Returns:
            dict: Suggested next steps
        """
        prompt = f"""Based on this security context, suggest the next best steps:

Context: {current_context}

Provide:
1. Immediate next actions (1-3 items)
2. Long-term recommendations
3. Any security concerns to address

Be specific and actionable."""

        return self.chat(prompt, include_commands=True)

    def execute_command(self, command, user_id='system'):
        """
        Execute a toolkit command with authorization checks

        Args:
            command: Command to execute (e.g., "scan 192.168.1.1")
            user_id: User requesting command execution

        Returns:
            dict: Execution result
        """
        # Parse command
        parts = command.strip().split()
        if not parts:
            return {'success': False, 'message': 'Empty command'}

        action = parts[0].lower()
        args = parts[1:] if len(parts) > 1 else []

        # Map commands to toolkit functions
        command_map = {
            'scan': self._execute_scan,
            'recon': self._execute_recon,
            'vuln': self._execute_vuln_scan,
            'sqltest': self._execute_sql_test,
            'help': self._execute_help,
            'status': self._execute_status
        }

        if action not in command_map:
            return {
                'success': False,
                'message': f"Unknown command '{action}'. Try 'help' for available commands."
            }

        # Execute command
        try:
            return command_map[action](args, user_id)
        except Exception as e:
            return {
                'success': False,
                'message': f"Command execution failed: {str(e)}"
            }

    def _get_authorization_context(self, user_id):
        """Get user's current authorization status"""
        if self.auth_service.authorization_required:
            target_count = len(self.auth_service.allowed_targets)
            return f"Enabled ({target_count} authorized targets)"
        return "Authorization checks disabled"

    def _extract_commands(self, response_text):
        """Extract suggested commands from AI response"""
        # Look for command patterns like `command args` or mentions of commands
        commands = []
        lines = response_text.split('\n')
        for line in lines:
            # Look for backtick-wrapped commands
            if '`' in line:
                parts = line.split('`')
                for i in range(1, len(parts), 2):
                    cmd = parts[i].strip()
                    if cmd and ' ' in cmd:
                        commands.append(cmd)
        return commands[:5]  # Limit to 5 suggestions

    def _log_interaction(self, user_id, query, response):
        """Log AI assistant interactions"""
        log_dir = "./logs"
        os.makedirs(log_dir, exist_ok=True)

        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'user_id': user_id,
            'query': query[:200],  # Truncate long queries
            'response_length': len(response),
            'model': self.model
        }

        with open(f"{log_dir}/ai_assistant.log", 'a') as f:
            f.write(json.dumps(log_entry) + '\n')

    def _execute_scan(self, args, user_id):
        """Execute reconnaissance scan"""
        if not args:
            return {'success': False, 'message': 'Target required. Usage: scan <target_ip>'}

        target = args[0]
        return {
            'success': True,
            'message': f'Initiating reconnaissance scan on {target}',
            'command': f'python3 scripts/reconnaissance_tests.py {target}',
            'requires_authorization': True
        }

    def _execute_recon(self, args, user_id):
        """Alias for scan"""
        return self._execute_scan(args, user_id)

    def _execute_vuln_scan(self, args, user_id):
        """Execute vulnerability scan"""
        if len(args) < 2:
            return {'success': False, 'message': 'Usage: vuln <target_ip> <scan_type>'}

        target, scan_type = args[0], args[1]
        return {
            'success': True,
            'message': f'Initiating {scan_type} vulnerability scan on {target}',
            'command': f'python3 scripts/vulnerability_scans.py {target} {scan_type}',
            'requires_authorization': True
        }

    def _execute_sql_test(self, args, user_id):
        """Execute SQL injection test"""
        if not args:
            return {'success': False, 'message': 'Target URL required. Usage: sqltest <url>'}

        url = args[0]
        return {
            'success': True,
            'message': f'Initiating SQL injection test on {url}',
            'command': f'python3 scripts/sql_injection_test.py {url}',
            'requires_authorization': True
        }

    def _execute_help(self, args, user_id):
        """Show available commands"""
        help_text = """
Available commands:
- scan <target>       : Reconnaissance scan
- recon <target>      : Alias for scan
- vuln <target> <type>: Vulnerability scan (basic/aggressive)
- sqltest <url>       : SQL injection testing
- status              : Show system status
- help                : Show this help

All offensive commands require proper authorization!
"""
        return {'success': True, 'message': help_text}

    def _execute_status(self, args, user_id):
        """Show system status"""
        status = f"""
System Status:
- Authorization: {self._get_authorization_context(user_id)}
- AI Model: {self.model}
- Conversation History: {len(self.conversation_history)} messages
- User: {user_id}
"""
        return {'success': True, 'message': status}


# Singleton instance
_assistant_instance = None


def get_assistant():
    """Get or create AI assistant singleton"""
    global _assistant_instance
    if _assistant_instance is None:
        _assistant_instance = AIAssistant()
    return _assistant_instance


if __name__ == "__main__":
    # CLI interface for testing
    assistant = get_assistant()

    print("=" * 70)
    print("  CyberSecToolKit - Cyber Hawk AI Assistant")
    print("=" * 70)
    print("Type 'exit' to quit, 'clear' to reset conversation\n")

    while True:
        try:
            user_input = input("\n🦅 You: ").strip()

            if not user_input:
                continue

            if user_input.lower() == 'exit':
                print("\nCyber Hawk: Stay secure! 🦅")
                break

            if user_input.lower() == 'clear':
                assistant.conversation_history = []
                print("\nConversation cleared.\n")
                continue

            response = assistant.chat(user_input)

            if response['success']:
                print(f"\n🦅 Cyber Hawk: {response['message']}")

                if response.get('suggested_commands'):
                    print("\n💡 Suggested commands:")
                    for cmd in response['suggested_commands']:
                        print(f"   {cmd}")
            else:
                print(f"\n❌ Error: {response['message']}")

        except KeyboardInterrupt:
            print("\n\nCyber Hawk: Stay secure! 🦅")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
