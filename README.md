<div align="center">

# 🛡️ CyberSecToolKit

### Professional Offensive Security Platform for Advanced Practitioners

[![Version](https://img.shields.io/badge/version-2.0-blue.svg)](https://github.com/shadowdevnotreal/CyberSecToolKit)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9+-yellow.svg)](https://www.python.org/)
[![Docker](https://img.shields.io/badge/docker-ready-blue.svg)](https://www.docker.com/)

---

### ⚠️ **CRITICAL WARNING - AUTHORIZED USE ONLY** ⚠️

**This is a professional offensive security toolkit containing real penetration testing tools.**

**YOU MUST have written authorization before conducting ANY security testing.**

**Unauthorized access to computer systems is ILLEGAL and punishable by law.**

---

**🚀 Red Team | Blue Team | Purple Team - We Don't Discriminate! 🚀**

*A comprehensive penetration testing and security operations platform for security professionals and researchers. Fire up your own cyber range and conduct real offensive security operations on authorized infrastructure.*

</div>

---

## 🎯 **What is CyberSecToolKit?**

CyberSecToolKit is a **professional-grade cyber range platform** designed for security practitioners, penetration testers, red teamers, and security researchers. It provides real offensive and defensive security tools with a modern web-based SOC interface for conducting authorized security assessments on your own infrastructure.

### 🔥 **Core Capabilities**

```
⚔️  Offensive Tools        🛡️  Defensive Analysis    🤖 AI Integration
🔍 Real-Time Scanning      📊 Threat Intelligence    ☁️  Cloud Deployment
🌐 Network Reconnaissance  📈 Advanced Analytics     🐳 Docker Ready
💥 Stress Testing          🧠 ML Threat Detection    ⚡ Real-Time Results
🦅 Cyber Hawk Assistant    📊 3D Visualizations      🔒 Enterprise Security
```

---

## ✨ **Key Features**

### ⚔️ **Offensive Security Tools**

<details open>
<summary><strong>Red Team Capabilities</strong> - Real exploitation and attack tools</summary>

- **🔍 Network Reconnaissance** - Full nmap integration with aggressive scanning modes
- **💉 SQL Injection Testing** - 12 comprehensive payloads with vulnerability detection
- **💥 DDoS Simulation** - Multi-threaded distributed stress testing up to 1000+ threads
- **🔨 Adaptive Stress Testing** - ML-powered load testing with Isolation Forest anomaly detection
- **🛡️ Vulnerability Scanning** - Real-time CVE detection with nmap NSE scripts
- **⚔️ Threat Simulations** - XSS, CSRF, command injection, and more

</details>

### 🛡️ **Defensive Security & Blue Team**

<details open>
<summary><strong>Security Operations Center</strong> - Professional SOC dashboard with live threat intelligence</summary>

- **📊 Real-Time Threat Intelligence** - Live vulnerability counts by severity (Critical/High/Medium/Low)
- **🤖 AI-Powered Analysis** - Groq AI integration for automated threat analysis and recommendations
- **📈 Vulnerability Distribution** - Visual analytics with severity-based charts
- **⏱️ Scan Timeline** - Real-time activity tracking and historical scan data
- **📡 Live Scanner Output** - SocketIO-powered real-time tool output streaming
- **🧠 ML Threat Detection** - Anomaly detection and threat classification with scikit-learn

</details>

### 🚀 **Infrastructure & Deployment**

<details open>
<summary><strong>Enterprise-Ready Deployment</strong> - Scalable cloud and container infrastructure</summary>

- **🐳 Docker Containerization** - Full multi-node deployment with docker-compose
- **☁️ Multi-Cloud Terraform** - AWS, GCP, and Azure deployment modules
- **🔧 Automated Deployment** - One-command cloud deployment with deploy_toolkit.sh
- **📊 Performance Monitoring** - Real-time CPU, memory, network, and disk metrics
- **🔒 Security Monitoring** - Comprehensive event logging with severity tracking
- **⚡ Scalable Architecture** - Supports concurrent scanning operations

</details>

---

## 🗂️ **Tool Arsenal**

### Offensive Tools

| Tool | Description | Use Case |
|------|-------------|----------|
| **reconnaissance_tests.py** | nmap-powered network mapping | Host discovery, port enumeration |
| **vulnerability_scans.py** | NSE script-based CVE detection | Vulnerability assessment |
| **sql_injection_test.py** | 12-payload SQL injection tester | Web application testing |
| **ddos_simulation.py** | Multi-threaded DDoS simulator | Infrastructure stress testing |
| **distributed_controller.py** | ML-powered adaptive stress testing | Advanced load testing |
| **password_cracking.py** | Password security testing & hash analysis | Password auditing, weakness detection |
| **packet_analyzer.py** | Network packet capture & protocol analysis | Traffic monitoring, security analysis |
| **web_app_security.py** | Web app vulnerability scanner (XSS, CSRF, file upload, etc.) | Web application penetration testing |

### Defensive & Analysis Tools

| Tool | Description | Use Case |
|------|-------------|----------|
| **anomaly_detection.py** | Isolation Forest ML model | Network anomaly detection |
| **threat_classification.py** | Random Forest classifier | Threat categorization |
| **groq_analysis.py** | AI-powered security analysis | Automated threat intelligence |
| **generate_reports.py** | Basic HTML reports | Quick penetration test documentation |
| **enhanced_reporting.py** | Interactive reports with AI insights | Executive presentations, stakeholder reports |
| **visualization_engine.py** | 3D network topology & threat heatmaps | Visual security analysis |
| **ai_assistant.py** | Cyber Hawk conversational AI | Natural language security guidance |
| **monitoring.py** | Security event logging | Audit trails and compliance |
| **performance_monitor.py** | Resource utilization tracking | Performance optimization |
| **ids_ips_system.py** | Intrusion Detection/Prevention System | Real-time threat detection & automated response |

---

## 🚀 **Quick Start**

### Prerequisites

```bash
# Required
- Python 3.9+
- Docker & docker-compose (optional)
- nmap (for scanning features)

# Optional but recommended
- Terraform (for cloud deployment)
- Groq API key (for AI analysis)
```

### Option 1: Local Setup

```bash
# Clone repository
git clone https://github.com/shadowdevnotreal/CyberSecToolKit.git
cd CyberSecToolKit

# Install dependencies
pip install -r requirements.txt

# Configure (optional: add Groq API key)
cp config.yaml.example config.yaml
# Edit config.yaml with your Groq API key

# Start web interface
python3 web/gui_server.py

# Access SOC Dashboard
# http://localhost:5000 (default: admin/admin_password)
```

### Option 2: Docker Deployment

```bash
# Build and run with docker-compose
docker-compose up -d

# Access multi-node setup
# Main node: http://localhost:5000
# Worker nodes: http://localhost:5001-5003

# Includes DVWA and nginx test targets
```

### Option 3: Cloud Deployment

```bash
# Deploy to AWS/GCP/Azure with Terraform
cd terraform
terraform init
terraform apply

# Or use automated deployment script
./scripts/deploy_toolkit.sh
```

---

## 🎮 **Usage**

### Web Interface (Recommended)

1. **Access SOC Dashboard** - http://localhost:5000
2. **Login** - Use admin credentials (admin/admin_password)
3. **Run Scans** - Click any tool to execute with real-time output
4. **Monitor Results** - View live scanner output and threat intelligence
5. **AI Analysis** - Get Groq-powered security recommendations
6. **Generate Reports** - Export comprehensive HTML reports

### CLI Usage

```bash
# Network reconnaissance
python3 scripts/reconnaissance_tests.py 192.168.1.1 aggressive

# Vulnerability scanning
python3 scripts/vulnerability_scans.py 192.168.1.1 aggressive

# SQL injection testing
python3 scripts/sql_injection_test.py http://testsite.local/login

# DDoS simulation (authorized targets only)
python3 scripts/ddos_simulation.py http://target.local 60 100

# Adaptive stress testing
python3 scripts/distributed_controller.py --target localhost --max-threads 1000

# AI-powered analysis
python3 scripts/groq_analysis.py --analyze network_traffic.json

# Generate comprehensive report
python3 scripts/generate_reports.py
```

---

## 🛡️ **Security Operations Center (SOC) Dashboard**

The web interface provides a professional SOC dashboard with:

- **🎯 Live Threat Intelligence** - Real-time vulnerability counts from actual scans
- **📊 Severity Distribution** - Visual charts showing Critical/High/Medium/Low threats
- **🤖 AI-Powered Insights** - Groq AI analyzes your security posture and provides recommendations
- **⏱️ Scan Timeline** - Historical view of all security operations
- **📡 Real-Time Output** - Live streaming of scanner output via SocketIO
- **⚔️ Attack Vectors** - Visualization of detected attack surfaces
- **🔧 Quick Actions** - One-click access to all offensive and defensive tools

---

## 🧠 **AI Integration (Groq)**

CyberSecToolKit integrates with Groq AI for advanced threat analysis:

```python
# Configure in config.yaml
groq:
  enabled: true
  api_key: "your_groq_api_key_here"
  model: "mixtral-8x7b-32768"
```

**AI Capabilities:**
- Automated security posture analysis
- Threat prioritization recommendations
- Vulnerability remediation guidance
- Network traffic pattern analysis
- Real-time security insights on SOC dashboard

---

## ⚙️ **Configuration**

### config.yaml

```yaml
# Deployment mode
deployment:
  mode: "professional"  # professional, training, research

# Security settings
security:
  require_authorization: true
  log_all_operations: true
  alert_on_critical: true

# Groq AI integration
groq:
  enabled: true
  api_key: "your_api_key_here"
  model: "mixtral-8x7b-32768"

# Scanning limits
scanning:
  max_concurrent_scans: 10
  rate_limit: 1000  # requests per second
  timeout: 600  # seconds
```

---

## 🏗️ **Architecture**

```
CyberSecToolKit/
├── scripts/              # Core tools and scanners
│   ├── reconnaissance_tests.py
│   ├── vulnerability_scans.py
│   ├── sql_injection_test.py
│   ├── ddos_simulation.py
│   ├── distributed_controller.py
│   ├── anomaly_detection.py
│   ├── threat_classification.py
│   ├── groq_analysis.py
│   ├── monitoring.py
│   └── performance_monitor.py
├── web/                  # Web interface
│   ├── gui_server.py     # Flask server with SocketIO
│   └── templates/        # SOC dashboard and tool pages
├── terraform/            # Multi-cloud infrastructure
│   ├── modules/aws/
│   ├── modules/gcp/
│   └── modules/azure/
├── Dockerfile            # Container configuration
├── docker-compose.yml    # Multi-node orchestration
└── config.yaml           # Platform configuration
```

---

## 🔒 **Authorization & Legal Use**

**⚠️ CRITICAL: AUTHORIZED USE ONLY ⚠️**

This platform contains real offensive security tools. You MUST:

✅ **Only use on infrastructure you own or have written authorization to test**
✅ **Obtain explicit permission before any penetration testing**
✅ **Comply with all applicable laws and regulations**
✅ **Use responsibly and ethically**

❌ **NEVER use these tools against unauthorized targets**
❌ **NEVER conduct attacks without explicit written authorization**
❌ **NEVER use for malicious purposes**

**Unauthorized access to computer systems is illegal.**

---

## 🤝 **Contributing**

We welcome contributions from security professionals and researchers:

```bash
git checkout -b feature/your-feature
# Make changes
git commit -m "Add feature: description"
git push origin feature/your-feature
```

**Contribution Guidelines:**
- All tools must be for authorized testing only
- Include authorization checks and warnings
- Comprehensive documentation required
- Test in isolated environments before submitting

---

## 📊 **Roadmap**

### Current (v2.0)
- ✅ Full offensive tool suite
- ✅ Professional SOC dashboard
- ✅ Groq AI integration
- ✅ Docker/Terraform deployment
- ✅ Real-time scanner output

### Upcoming (v2.1)
- [x] ✅ Enhanced reporting capabilities (Batch B7.2)
- [x] ✅ Password cracking & hash analysis (Batch B7.2)
- [x] ✅ Network packet analysis (Batch B7.2)
- [x] ✅ Web application attack suite - XSS, CSRF, file upload, directory traversal, command injection (Batch B7.2)
- [ ] Additional exploit modules
- [ ] Advanced evasion techniques
- [ ] Metasploit integration
- [ ] Custom payload generation

### Future (v3.0)
- [ ] Distributed scanning infrastructure
- [ ] Advanced C2 capabilities
- [ ] Mobile application testing
- [ ] IoT device scanning
- [ ] Cloud security assessment

---

## 📄 **License**

MIT License - See [LICENSE](LICENSE) file for details.

**Use responsibly. Authorized testing only.**

---

## 🙏 **Acknowledgments**

Built for security professionals, by security professionals.

Special thanks to:
- The offensive security community
- Open source security tool developers
- Groq AI for advanced threat analysis
- Contributors and testers

---

<div align="center">

**🛡️ CyberSecToolKit v2.0 - Professional Cyber Range Platform**

*Red Team | Blue Team | Purple Team - We Don't Discriminate!*

**Made with ⚔️ for Security Professionals**

[![GitHub](https://img.shields.io/badge/GitHub-Professional_Tools-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/shadowdevnotreal)

**Last Updated**: January 2025 | **Status**: Active Development

*"Fire up your own cyber range and test your infrastructure safely."*

</div>
