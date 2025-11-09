#!/usr/bin/env python3
"""
CyberSecToolKit Web Dashboard
Flask-based web interface with role-based access control
"""

from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_socketio import SocketIO, emit
from flask_login import LoginManager, UserMixin, login_required, login_user, logout_user, current_user
import psutil
import json
import os
import time
import datetime

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'cybersec_toolkit_secret_key_change_in_production')
socketio = SocketIO(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

class User(UserMixin):
    def __init__(self, id, role='student'):
        self.id = id
        self.role = role

# Enhanced user storage with roles matching bash script
users = {
    'admin': {'password': 'admin_password', 'role': 'admin'},
    'student': {'password': 'student_password', 'role': 'student'},
    'student1': {'password': 'student_password', 'role': 'student'},
    'student2': {'password': 'student_password', 'role': 'student'}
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

@app.route('/dashboard')
@login_required
def dashboard():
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

# Admin-only routes
@app.route('/threat_simulations')
@login_required
def threat_simulations():
    if current_user.role != 'admin':
        log_security_event(current_user.id, 'unauthorized_access_attempt', '/threat_simulations')
        return render_template('error.html',
                             message="Access Denied: Admin privileges required",
                             role=current_user.role), 403
    return render_template('threat_simulations.html', role=current_user.role)

@app.route('/stress_tests')
@login_required
def stress_tests():
    if current_user.role != 'admin':
        log_security_event(current_user.id, 'unauthorized_access_attempt', '/stress_tests')
        return render_template('error.html',
                             message="Access Denied: Admin privileges required",
                             role=current_user.role), 403
    return render_template('stress_tests.html', role=current_user.role)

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

# WebSocket handlers for real-time updates
@socketio.on('connect')
def handle_connect():
    print(f"[+] Client connected: {request.sid}")

@socketio.on('disconnect')
def handle_disconnect():
    print(f"[+] Client disconnected: {request.sid}")

@socketio.on('request_live_metrics')
def handle_live_metrics_request():
    """Stream live metrics to connected clients"""
    try:
        metrics = {
            "cpu_usage": psutil.cpu_percent(interval=None),
            "memory_usage": psutil.virtual_memory().percent,
            "disk_usage": psutil.disk_usage('/').percent,
            "timestamp": datetime.datetime.now().isoformat()
        }
        emit('update_metrics', metrics)
    except Exception as e:
        print(f"[-] Error in live metrics: {e}")

if __name__ == '__main__':
    # Ensure necessary directories exist
    os.makedirs('./logs', exist_ok=True)
    os.makedirs('./static/logs/reports', exist_ok=True)

    print("[+] Starting CyberSecToolKit Web Dashboard...")
    print("[*] Access at: http://localhost:5000")
    print("[*] Default credentials:")
    print("    Admin: admin/admin_password")
    print("    Student: student/student_password")

    socketio.run(app, host='0.0.0.0', port=5000, debug=False)
