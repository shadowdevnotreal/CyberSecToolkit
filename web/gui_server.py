#!/usr/bin/env python3
"""
CyberSecToolKit Web Dashboard
Flask-based web interface with role-based access control
Enhanced with CSRF protection, rate limiting, and XSS prevention
"""

from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_socketio import SocketIO, emit
from flask_login import LoginManager, UserMixin, login_required, login_user, logout_user, current_user
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import psutil
import json
import os
import time
import datetime
import subprocess
import threading
import sys
import html

# Load configuration
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
from config import config
from logging_utils import setup_logger

# Setup logging
logger = setup_logger(__name__, 'web_dashboard.log')

app = Flask(__name__)
# Use secure secret key from config.yaml
app.secret_key = config.get('web.secret_key', os.urandom(64).hex())

# Session management configuration
app.config['PERMANENT_SESSION_LIFETIME'] = datetime.timedelta(minutes=config.get('auth.session_timeout', 60))
app.config['SESSION_COOKIE_SECURE'] = False  # Set to True in production with HTTPS
app.config['SESSION_COOKIE_HTTPONLY'] = True  # Prevent JavaScript access to session cookie
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'  # CSRF protection
app.config['SESSION_REFRESH_EACH_REQUEST'] = True  # Refresh session on each request

# Enable CSRF protection
csrf = CSRFProtect(app)
app.config['WTF_CSRF_TIME_LIMIT'] = None  # CSRF tokens don't expire
app.config['WTF_CSRF_SSL_STRICT'] = False  # Allow non-HTTPS in development

# Configure rate limiting
limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=[f"{config.get('security.rate_limit', 100)} per minute"],
    storage_uri="memory://"
)

# Configure security headers
@app.after_request
def add_security_headers(response):
    """Add security headers to all responses"""
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'SAMEORIGIN'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    response.headers['Content-Security-Policy'] = "default-src 'self'; script-src 'self' 'unsafe-inline' https://cdn.socket.io; style-src 'self' 'unsafe-inline'"
    return response

@app.before_request
def check_session_timeout():
    """
    Check session timeout and enforce inactivity limits.
    Updates last_activity timestamp on each request.
    """
    # Skip timeout check for login/logout/static routes and health checks
    if request.endpoint in ['login', 'logout', 'static', 'health_check', 'readiness_check']:
        return

    # Only check timeout for authenticated users
    if current_user.is_authenticated:
        last_activity = session.get('last_activity')

        if last_activity:
            last_activity_time = datetime.datetime.fromisoformat(last_activity)
            session_timeout = datetime.timedelta(minutes=config.get('auth.session_timeout', 60))

            # Check if session has expired
            if datetime.datetime.now() - last_activity_time > session_timeout:
                username = current_user.id
                log_auth_event(username, 'session_timeout')
                logout_user()
                session.clear()
                flash('Your session has expired. Please login again.', 'warning')
                return redirect(url_for('login'))

        # Update last activity timestamp
        session['last_activity'] = datetime.datetime.now().isoformat()

socketio = SocketIO(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

class User(UserMixin):
    """
    User model for Flask-Login authentication.

    Represents an authenticated user in the CyberSecToolKit web dashboard.
    All users are vetted security professionals with admin access to offensive tools.

    Attributes:
        id (str): Unique user identifier (username from config.yaml)
        role (str): User role, defaults to 'admin' for all authorized users

    Note:
        This is a security-focused application where all authenticated users
        have full administrative access to penetration testing tools.
        Implement granular RBAC if multiple access levels are needed.
    """
    def __init__(self, id, role='admin'):
        self.id = id
        self.role = role

# Load admin credentials from config.yaml
_admin_username = config.get('auth.admin.username', 'admin')
_admin_password = config.get('auth.admin.password', 'password')

# Admin-only authentication (all users are vetted)
users = {
    _admin_username: {'password': _admin_password, 'role': 'admin'}
}

@login_manager.user_loader
def load_user(user_id):
    if user_id in users:
        return User(user_id, users[user_id]['role'])
    return None

def log_auth_event(username, event_type):
    """Log authentication events"""
    os.makedirs('./logs', exist_ok=True)
    with open('./logs/auth.log', 'a') as f:
        timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        f.write(f"{timestamp} - {username} - {event_type}\n")

def log_security_event(username, event_type, resource):
    """Log security events"""
    os.makedirs('./logs', exist_ok=True)
    with open('./logs/security.log', 'a') as f:
        timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        f.write(f"{timestamp} - {username} - {event_type} - {resource}\n")

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')

        if username in users and users[username]['password'] == password:
            user = User(username, users[username]['role'])
            login_user(user)

            # Enable session management with configured timeout
            session.permanent = True
            session['last_activity'] = datetime.datetime.now().isoformat()
            session['login_time'] = datetime.datetime.now().isoformat()

            log_auth_event(username, 'login_success')
            return redirect(url_for('dashboard'))
        else:
            log_auth_event(username, 'login_failed')
            return render_template('login.html', error="Invalid credentials")

    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    username = current_user.id
    log_auth_event(username, 'logout')
    logout_user()
    return redirect(url_for('login'))

# Health Check Endpoints (OPS-002)
@app.route('/health')
def health_check():
    """
    Basic health check endpoint for monitoring.
    Returns 200 OK if the application is running.
    No authentication required - used by load balancers and monitoring systems.
    """
    return jsonify({
        'status': 'healthy',
        'service': 'CyberSecToolKit',
        'version': '1.0.0',
        'timestamp': datetime.datetime.now().isoformat()
    }), 200

@app.route('/ready')
def readiness_check():
    """
    Readiness check endpoint for container orchestration.
    Returns 200 OK if the application is ready to serve traffic.
    Checks critical dependencies and configuration.
    """
    checks = {
        'config_loaded': False,
        'secret_key_configured': False,
        'auth_service_available': False
    }

    try:
        # Check if configuration is loaded
        checks['config_loaded'] = config is not None

        # Check if secret key is configured
        checks['secret_key_configured'] = app.secret_key is not None and len(app.secret_key) > 0

        # Check if authorization service is available
        try:
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
            from authorization_service import get_auth_service
            auth = get_auth_service()
            checks['auth_service_available'] = auth is not None
        except:
            checks['auth_service_available'] = False

        # Determine overall readiness
        all_ready = all(checks.values())

        response = {
            'status': 'ready' if all_ready else 'not_ready',
            'service': 'CyberSecToolKit',
            'checks': checks,
            'timestamp': datetime.datetime.now().isoformat()
        }

        return jsonify(response), 200 if all_ready else 503

    except Exception as e:
        return jsonify({
            'status': 'error',
            'service': 'CyberSecToolKit',
            'error': str(e),
            'timestamp': datetime.datetime.now().isoformat()
        }), 503

@app.route('/soc_dashboard')
@login_required
def soc_dashboard():
    """Security Operations Center Dashboard - Main threat intelligence view"""
    return render_template('soc_dashboard.html',
                         username=current_user.id,
                         role=current_user.role)

@app.route('/dashboard')
@login_required
def dashboard():
    # Redirect to SOC dashboard by default
    return redirect(url_for('soc_dashboard'))

@app.route('/dashboard/classic')
@login_required
def classic_dashboard():
    """Classic dashboard with system metrics"""
    # Get system metrics
    cpu_usage = psutil.cpu_percent(interval=0.1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')

    metrics = {
        'cpu_usage': cpu_usage,
        'memory_usage': memory.percent,
        'memory_available': round(memory.available / (1024**3), 2),  # GB
        'disk_usage': disk.percent,
        'disk_free': round(disk.free / (1024**3), 2)  # GB
    }

    return render_template('dashboard.html',
                         role=current_user.role,
                         username=current_user.id,
                         metrics=metrics)

@app.route('/logs')
@login_required
def view_logs():
    try:
        log_file = './logs/centralized.log'
        if os.path.exists(log_file):
            with open(log_file, 'r') as f:
                logs = f.read()
        else:
            logs = "No logs found yet."

        return render_template('logs.html',
                             role=current_user.role,
                             logs=logs)
    except Exception as e:
        return render_template('logs.html',
                             role=current_user.role,
                             logs=f"Error reading logs: {str(e)}")

@app.route('/reconnaissance')
@login_required
def reconnaissance():
    return render_template('reconnaissance.html', role=current_user.role)

@app.route('/vulnerability_scan')
@login_required
def vulnerability_scan():
    return render_template('vulnerability_scan.html', role=current_user.role)

# Feature routes
@app.route('/threat_simulations')
@login_required
def threat_simulations():
    return render_template('threat_simulations.html', role=current_user.role)

@app.route('/stress_tests')
@login_required
def stress_tests():
    return render_template('stress_tests.html', role=current_user.role)

@app.route('/anomaly_detection')
@login_required
def anomaly_detection_page():
    return render_template('anomaly_detection.html', role=current_user.role)

@app.route('/threat_classification')
@login_required
def threat_classification_page():
    return render_template('threat_classification.html', role=current_user.role)

@app.route('/data_management')
@login_required
def data_management_page():
    return render_template('data_management.html', role=current_user.role)

@app.route('/groq_analysis')
@login_required
def groq_analysis_page():
    return render_template('groq_analysis.html', role=current_user.role)

@app.route('/reports')
@login_required
def reports_page():
    return render_template('reports.html', role=current_user.role)

# API endpoints for real-time metrics
@app.route('/api/metrics')
@login_required
def api_metrics():
    metrics = {
        "cpu_usage": psutil.cpu_percent(interval=0.1),
        "memory_usage": psutil.virtual_memory().percent,
        "disk_usage": psutil.disk_usage('/').percent,
        "timestamp": datetime.datetime.now().isoformat()
    }
    return jsonify(metrics)

@app.route('/api/threat_intelligence')
@login_required
def api_threat_intelligence():
    """Get threat intelligence data for SOC dashboard"""
    import glob
    import re

    threats = {
        'critical': 0,
        'high': 0,
        'medium': 0,
        'low': 0,
        'total_scans': 0,
        'total_vulnerabilities': 0,
        'recent_scans': []
    }

    # Parse reconnaissance logs
    recon_logs = glob.glob('./logs/reconnaissance_*.json')
    threats['total_scans'] += len(recon_logs)

    for log_file in recon_logs[-5:]:  # Last 5 scans
        try:
            with open(log_file, 'r') as f:
                data = json.load(f)
                threats['recent_scans'].append({
                    'type': 'reconnaissance',
                    'timestamp': data.get('timestamp', 'Unknown'),
                    'target': data.get('target', 'Unknown')
                })
        except:
            pass

    # Parse vulnerability scan logs
    vuln_log = './logs/vulnerability_scan_results.log'
    if os.path.exists(vuln_log):
        with open(vuln_log, 'r') as f:
            content = f.read()
            # Count severity keywords
            threats['critical'] += len(re.findall(r'critical', content, re.IGNORECASE))
            threats['high'] += len(re.findall(r'high', content, re.IGNORECASE))
            threats['medium'] += len(re.findall(r'medium', content, re.IGNORECASE))
            threats['low'] += len(re.findall(r'low', content, re.IGNORECASE))

    # Parse SQL injection logs
    sql_logs = glob.glob('./logs/sql_injection_*.json')
    for log_file in sql_logs:
        try:
            with open(log_file, 'r') as f:
                data = json.load(f)
                vulns = sum(1 for r in data.get('results', []) if r.get('potential_vulnerability'))
                if vulns > 0:
                    threats['high'] += vulns
        except:
            pass

    threats['total_vulnerabilities'] = (threats['critical'] + threats['high'] +
                                       threats['medium'] + threats['low'])

    return jsonify(threats)

@app.route('/api/ai_insights')
@login_required
def api_ai_insights():
    """Get AI-powered security insights using Groq"""
    insights = []

    # Check if Groq is available
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
        from config import is_service_enabled, get_api_key

        if is_service_enabled('groq'):
            from groq import Groq
            api_key = get_api_key('groq')

            if api_key and api_key != "your_groq_api_key_here":
                client = Groq(api_key=api_key)

                # Generate AI insights based on current system state
                response = client.chat.completions.create(
                    model="mixtral-8x7b-32768",
                    messages=[{
                        "role": "system",
                        "content": "You are a cybersecurity AI assistant. Provide 3-5 brief security recommendations."
                    }, {
                        "role": "user",
                        "content": "Analyze current security posture and provide top priority recommendations."
                    }],
                    temperature=0.3,
                    max_tokens=300
                )

                analysis = response.choices[0].message.content
                insights = [line.strip() for line in analysis.split('\n') if line.strip()]
            else:
                insights = ["⚠️ Groq API key not configured - Add API key to config.yaml for AI insights"]
        else:
            insights = ["⚠️ Groq AI not enabled - Enable in config.yaml for AI-powered analysis"]
    except ImportError:
        insights = ["⚠️ Groq library not installed - Run: pip install groq"]
    except Exception as e:
        insights = [f"⚠️ AI analysis error: {str(e)}"]

    # Fallback to rule-based insights
    if not insights or len(insights) == 0:
        insights = [
            "⚠️ Regular security scans recommended - Schedule daily vulnerability assessments",
            "✓ Implement network segmentation to limit lateral movement",
            "⚠️ Review and update firewall rules quarterly",
            "✓ Enable multi-factor authentication for all administrative accounts",
            "⚠️ Monitor for unusual login patterns and failed authentication attempts"
        ]

    return jsonify({'insights': insights})

# Helper function to run scripts and stream output
def run_script_with_output(script_path, args):
    """Run a Python script and emit output to all connected clients via SocketIO"""
    try:
        # Get absolute path relative to project root
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        script_full_path = os.path.join(project_root, script_path.lstrip('../'))

        cmd = [sys.executable, script_full_path] + args
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            universal_newlines=True,
            cwd=project_root
        )

        # Stream output line by line
        for line in process.stdout:
            socketio.emit('script_output', {'data': line}, broadcast=True)

        process.wait()

        # Send completion message
        if process.returncode == 0:
            socketio.emit('script_complete', {'status': 'success', 'code': process.returncode}, broadcast=True)
        else:
            socketio.emit('script_complete', {'status': 'error', 'code': process.returncode}, broadcast=True)

    except Exception as e:
        socketio.emit('script_output', {'data': f'\n[ERROR] {str(e)}\n'}, broadcast=True)
        socketio.emit('script_complete', {'status': 'error', 'message': str(e)}, broadcast=True)

# API endpoint for reconnaissance tests
@app.route('/api/run_reconnaissance', methods=['POST'])
@login_required
def api_run_reconnaissance():
    data = request.json
    target = data.get('target', '')
    scan_type = data.get('scan_type', 'quick')

    if not target:
        return jsonify({'status': 'error', 'message': 'Target is required'}), 400

    log_security_event(current_user.id, 'reconnaissance', target)

    # Run script in background thread
    thread = threading.Thread(
        target=run_script_with_output,
        args=('../scripts/reconnaissance_tests.py', ['--target', target, '--scan-type', scan_type])
    )
    thread.start()

    return jsonify({'status': 'started', 'message': 'Reconnaissance scan started'})

# API endpoint for vulnerability scans
@app.route('/api/run_vulnerability_scan', methods=['POST'])
@login_required
def api_run_vulnerability_scan():
    data = request.json
    target = data.get('target', '')
    scan_type = data.get('scan_type', 'quick')

    if not target:
        return jsonify({'status': 'error', 'message': 'Target is required'}), 400

    log_security_event(current_user.id, 'vulnerability_scan', target)

    thread = threading.Thread(
        target=run_script_with_output,
        args=('../scripts/vulnerability_scans.py', [target, scan_type])
    )
    thread.start()

    return jsonify({'status': 'started', 'message': 'Vulnerability scan started'})

# API endpoint for threat simulations
@app.route('/api/run_threat_simulation', methods=['POST'])
@login_required
def api_run_threat_simulation():
    data = request.json
    sim_type = data.get('type', 'sql')

    log_security_event(current_user.id, 'threat_simulation', sim_type)

    script_map = {
        'sql': '../scripts/sql_injection_test.py',
        'ddos': '../scripts/ddos_simulation.py'
    }

    script = script_map.get(sim_type)
    if not script:
        return jsonify({'status': 'error', 'message': 'Invalid simulation type'}), 400

    thread = threading.Thread(
        target=run_script_with_output,
        args=(script, [])
    )
    thread.start()

    return jsonify({'status': 'started', 'message': f'{sim_type.upper()} simulation started'})

# API endpoint for stress tests
@app.route('/api/run_stress_test', methods=['POST'])
@login_required
def api_run_stress_test():
    data = request.json
    target = data.get('target', 'localhost')
    initial_threads = data.get('initial_threads', '10')
    max_threads = data.get('max_threads', '50')
    duration = data.get('duration', '60')

    log_security_event(current_user.id, 'stress_test', target)

    args = [
        '--target', target,
        '--initial-threads', str(initial_threads),
        '--max-threads', str(max_threads),
        '--duration', str(duration)
    ]

    thread = threading.Thread(
        target=run_script_with_output,
        args=('../scripts/distributed_controller.py', args)
    )
    thread.start()

    return jsonify({'status': 'started', 'message': 'Stress test started'})

# API endpoint for report generation
@app.route('/api/generate_report', methods=['POST'])
@login_required
def api_generate_report():
    log_security_event(current_user.id, 'generate_report', 'all')

    thread = threading.Thread(
        target=run_script_with_output,
        args=('../scripts/generate_reports.py', [])
    )
    thread.start()

    return jsonify({'status': 'started', 'message': 'Report generation started'})

# API endpoint for anomaly detection
@app.route('/api/run_anomaly_detection', methods=['POST'])
@login_required
def api_run_anomaly_detection():
    data = request.json
    data_file = data.get('data_file', '')

    log_security_event(current_user.id, 'anomaly_detection', data_file or 'default')

    args = ['--data-file', data_file] if data_file else []

    thread = threading.Thread(
        target=run_script_with_output,
        args=('../scripts/anomaly_detection.py', args)
    )
    thread.start()

    return jsonify({'status': 'started', 'message': 'Anomaly detection started'})

# API endpoint for threat classification
@app.route('/api/run_threat_classification', methods=['POST'])
@login_required
def api_run_threat_classification():
    log_security_event(current_user.id, 'threat_classification', 'ml_model')

    thread = threading.Thread(
        target=run_script_with_output,
        args=('../scripts/threat_classification.py', [])
    )
    thread.start()

    return jsonify({'status': 'started', 'message': 'Threat classification started'})

# API endpoint for data management
@app.route('/api/run_data_management', methods=['POST'])
@login_required
def api_run_data_management():
    data = request.json
    operation = data.get('operation', 'aggregate')

    log_security_event(current_user.id, 'data_management', operation)

    script_map = {
        'aggregate': '../scripts/data_aggregator.py',
        'generate': '../scripts/generate_training_data.py',
        'visualize': '../scripts/generate_visualizations.py'
    }

    script = script_map.get(operation)
    if not script:
        return jsonify({'status': 'error', 'message': 'Invalid operation'}), 400

    thread = threading.Thread(
        target=run_script_with_output,
        args=(script, [])
    )
    thread.start()

    return jsonify({'status': 'started', 'message': f'{operation.capitalize()} operation started'})

# API endpoint for Groq AI analysis
@app.route('/api/run_groq_analysis', methods=['POST'])
@login_required
def api_run_groq_analysis():
    data = request.json
    data_file = data.get('data_file', '')
    analysis_type = data.get('analysis_type', 'network')

    log_security_event(current_user.id, 'groq_analysis', analysis_type)

    args = []
    if data_file:
        args.extend(['--data-file', data_file])
    if analysis_type:
        args.extend(['--analysis-type', analysis_type])

    thread = threading.Thread(
        target=run_script_with_output,
        args=('../scripts/groq_analysis.py', args)
    )
    thread.start()

    return jsonify({'status': 'started', 'message': 'Groq AI analysis started'})

# WebSocket handlers for real-time updates with authentication
@socketio.on('connect')
def handle_connect():
    """
    Handle SocketIO connection with authentication check.
    Rejects unauthenticated connections for security.
    """
    if not current_user.is_authenticated:
        logger.warning(f"Unauthorized SocketIO connection attempt from {request.sid}")
        return False  # Reject connection

    logger.info(f"Authenticated client connected: {request.sid} (user: {current_user.id})")
    return True

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    user_info = current_user.id if current_user.is_authenticated else 'unauthenticated'
    logger.info(f"Client disconnected: {request.sid} (user: {user_info})")

@socketio.on('request_live_metrics')
def handle_live_metrics_request():
    """
    Stream live metrics to connected clients.
    Requires authentication - only authenticated users can request metrics.
    """
    if not current_user.is_authenticated:
        logger.warning(f"Unauthorized metrics request from {request.sid}")
        emit('error', {'message': 'Authentication required'})
        return

    try:
        metrics = {
            "cpu_usage": psutil.cpu_percent(interval=None),
            "memory_usage": psutil.virtual_memory().percent,
            "disk_usage": psutil.disk_usage('/').percent,
            "timestamp": datetime.datetime.now().isoformat()
        }
        emit('update_metrics', metrics)
    except Exception as e:
        logger.error(f"Error in live metrics: {e}")
        emit('error', {'message': 'Failed to retrieve metrics'})

# AI Assistant Endpoints (Batch B5 Enhancement - Cyber Hawk)
@app.route('/api/chat', methods=['POST'])
@login_required
@limiter.limit("20 per minute")
def chat_with_ai():
    """
    AI chatbot endpoint - Cyber Hawk assistant
    Provides natural language interface to all toolkit features
    """
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()

        if not user_message:
            return jsonify({'success': False, 'error': 'Message required'}), 400

        # Import AI assistant
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
        from ai_assistant import get_assistant

        assistant = get_assistant()
        response = assistant.chat(user_message, user_id=current_user.id)

        return jsonify(response), 200 if response['success'] else 500

    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'AI assistant error: {str(e)}'
        }), 500

@app.route('/api/explain_report', methods=['POST'])
@login_required
@limiter.limit("10 per minute")
def explain_report():
    """
    Explain a security report using AI
    """
    try:
        data = request.get_json()
        report_data = data.get('report')

        if not report_data:
            return jsonify({'success': False, 'error': 'Report data required'}), 400

        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
        from ai_assistant import get_assistant

        assistant = get_assistant()
        response = assistant.explain_report(report_data)

        return jsonify(response), 200 if response['success'] else 500

    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Report explanation error: {str(e)}'
        }), 500

@app.route('/api/execute_command', methods=['POST'])
@login_required
@limiter.limit("10 per minute")
def execute_command():
    """
    Execute toolkit command via AI assistant
    Requires proper authorization
    """
    try:
        data = request.get_json()
        command = data.get('command', '').strip()

        if not command:
            return jsonify({'success': False, 'error': 'Command required'}), 400

        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
        from ai_assistant import get_assistant

        assistant = get_assistant()
        response = assistant.execute_command(command, user_id=current_user.id)

        # Log command execution attempt
        log_security_event(current_user.id, 'ai_command_execution', command)

        return jsonify(response), 200 if response['success'] else 400

    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Command execution error: {str(e)}'
        }), 500


# ============================================================================
# VISUALIZATION API ENDPOINTS (Batch B6)
# ============================================================================

@app.route('/api/visualize/network', methods=['POST'])
@login_required
@limiter.limit("20 per minute")
def visualize_network():
    """
    Create interactive 3D network topology visualization

    Request JSON:
    {
        "nodes": [{"id": "node1", "label": "Server", "type": "server", "status": "active"}, ...],
        "edges": [{"source": "node1", "target": "node2", "weight": 10}, ...],
        "title": "Network Topology"
    }
    """
    try:
        data = request.get_json()
        nodes = data.get('nodes', [])
        edges = data.get('edges', [])
        title = data.get('title', 'Network Topology')

        if not nodes:
            return jsonify({'success': False, 'error': 'Nodes required'}), 400

        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
        from visualization_engine import get_visualization_engine

        viz = get_visualization_engine()
        result = viz.create_3d_network_topology(nodes, edges, title)

        log_security_event(current_user.id, 'visualization_created', 'network_topology')

        return jsonify({
            'success': True,
            'html': result['html'],
            'filename': result['filename'],
            'filepath': result['filepath']
        }), 200

    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Network visualization error: {str(e)}'
        }), 500


@app.route('/api/visualize/threats', methods=['POST'])
@login_required
@limiter.limit("20 per minute")
def visualize_threats():
    """
    Create threat intelligence heatmap

    Request JSON:
    {
        "threat_data": {...},  # DataFrame-compatible dict or values
        "title": "Threat Heatmap"
    }
    """
    try:
        data = request.get_json()
        threat_data = data.get('threat_data', {})
        title = data.get('title', 'Threat Intelligence Heatmap')

        if not threat_data:
            return jsonify({'success': False, 'error': 'Threat data required'}), 400

        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
        from visualization_engine import get_visualization_engine

        viz = get_visualization_engine()
        result = viz.create_threat_heatmap(threat_data, title)

        log_security_event(current_user.id, 'visualization_created', 'threat_heatmap')

        return jsonify({
            'success': True,
            'html': result['html'],
            'filename': result['filename'],
            'filepath': result['filepath']
        }), 200

    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Threat visualization error: {str(e)}'
        }), 500


@app.route('/api/visualize/metrics', methods=['POST'])
@login_required
@limiter.limit("20 per minute")
def visualize_metrics():
    """
    Create real-time SOC/NOC metrics dashboard

    Request JSON:
    {
        "metrics_history": [
            {
                "timestamp": "2025-11-19T10:00:00",
                "cpu_usage": 45.2,
                "memory_usage": 62.1,
                "network_traffic": 150.3,
                "threat_events": 3
            },
            ...
        ]
    }
    """
    try:
        data = request.get_json()
        metrics_history = data.get('metrics_history', [])

        if not metrics_history:
            return jsonify({'success': False, 'error': 'Metrics history required'}), 400

        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
        from visualization_engine import get_visualization_engine

        viz = get_visualization_engine()
        result = viz.create_realtime_metrics_dashboard(metrics_history)

        log_security_event(current_user.id, 'visualization_created', 'metrics_dashboard')

        return jsonify({
            'success': True,
            'html': result['html'],
            'filename': result['filename'],
            'filepath': result['filepath']
        }), 200

    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Metrics visualization error: {str(e)}'
        }), 500


@app.route('/api/visualize/attacks', methods=['POST'])
@login_required
@limiter.limit("20 per minute")
def visualize_attacks():
    """
    Create 3D attack pattern visualization

    Request JSON:
    {
        "attack_data": [
            {"x": 1, "y": 2, "z": 3, "type": "SQL Injection", "severity": "high", "size": 15},
            ...
        ]
    }
    """
    try:
        data = request.get_json()
        attack_data = data.get('attack_data', [])

        if not attack_data:
            return jsonify({'success': False, 'error': 'Attack data required'}), 400

        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
        from visualization_engine import get_visualization_engine

        viz = get_visualization_engine()
        result = viz.create_attack_pattern_3d(attack_data)

        log_security_event(current_user.id, 'visualization_created', 'attack_pattern')

        return jsonify({
            'success': True,
            'html': result['html'],
            'filename': result['filename'],
            'filepath': result['filepath']
        }), 200

    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Attack visualization error: {str(e)}'
        }), 500


@app.route('/api/visualize/timeline', methods=['POST'])
@login_required
@limiter.limit("20 per minute")
def visualize_timeline():
    """
    Create interactive security events timeline

    Request JSON:
    {
        "events": [
            {
                "timestamp": "2025-11-19T10:00:00",
                "event_type": "Login Attempt",
                "severity": "info",
                "description": "Failed login from 192.168.1.100"
            },
            ...
        ]
    }
    """
    try:
        data = request.get_json()
        events = data.get('events', [])

        if not events:
            return jsonify({'success': False, 'error': 'Events required'}), 400

        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
        from visualization_engine import get_visualization_engine

        viz = get_visualization_engine()
        result = viz.create_security_timeline(events)

        log_security_event(current_user.id, 'visualization_created', 'security_timeline')

        return jsonify({
            'success': True,
            'html': result['html'],
            'filename': result['filename'],
            'filepath': result['filepath']
        }), 200

    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Timeline visualization error: {str(e)}'
        }), 500


if __name__ == '__main__':
    # Ensure necessary directories exist
    os.makedirs('./logs', exist_ok=True)
    os.makedirs('./static/logs/reports', exist_ok=True)

    # Get host and port from config
    host = config.get('web.host', '0.0.0.0')
    port = config.get('web.port', 5000)
    debug = config.get('web.debug', False)

    print("=" * 70)
    print("  CyberSecToolKit - Offensive Security Platform")
    print("=" * 70)
    print(f"[+] Web Dashboard starting...")
    print(f"[*] Access at: http://localhost:{port}")
    print(f"[*] Admin credentials configured in config.yaml")
    print("[!] WARNING: For authorized penetration testing only")
    print("[!] Ensure you have written authorization before using offensive tools")
    print("=" * 70)

    socketio.run(app, host=host, port=port, debug=debug)
