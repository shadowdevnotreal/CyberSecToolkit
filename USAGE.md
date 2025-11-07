# CyberSecToolKit - Usage Guide

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/shadowdevnotreal/CyberSecToolkit.git
cd CyberSecToolKit

# Run the main script (it will check dependencies)
./CyberSecToolKit.sh
```

### First Run

1. **Authentication**:
   - Admin: `admin` / `admin_password`
   - Student: `student` / `student_password`

2. **The script will**:
   - Show an epic ASCII art banner with terminal effects
   - Check for dependencies
   - Offer to create virtual environment if needed
   - Launch the interactive menu

## 📋 Menu Options

### Student-Accessible Features

1. **🔍 Run Reconnaissance Tests** - Network discovery and scanning
2. **🔒 Run Vulnerability Scans** - Vulnerability assessment
3. **📊 Generate Reports & Analytics** - Create comprehensive reports
4. **📈 Aggregate Data for Insights** - Prepare data for analysis
5. **🌐 Launch Web Dashboard** - Start Flask web interface
6. **📋 View Centralized Logs** - View activity logs
7. **⚙️ System Configuration** - View settings and system info
8. **🛠️ Install/Update Dependencies** - Manage Python packages

### Admin-Only Features

3. **🎯 Simulate Threats** - Educational threat simulations
4. **💪 Run Stress Tests** - Adaptive stress testing
6. **🤖 Run Anomaly Detection (ML)** - ML-based anomaly detection
7. **🧠 Run Threat Classification (ML)** - ML-based threat categorization

## 🎨 Terminal Effects

The main script includes:
- **ASCII Art Banner**: Epic CyberSecToolKit logo
- **Matrix Rain**: Brief digital rain effect
- **Typewriter Text**: Retro-style text output
- **Color Coding**:
  - 🟢 Green: Success messages
  - 🔴 Red: Errors and warnings
  - 🔵 Cyan: Information
  - 🟡 Yellow: Warnings
- **Loading Bars**: Animated progress indicators
- **Glitch Effects**: Brief glitch animations

## 📁 Project Structure

```
CyberSecToolKit/
├── CyberSecToolKit.sh          # 🎯 MAIN ENTRY POINT
├── toolkit/                     # Python CLI package
│   ├── cli.py                   # Click-based commands
│   ├── connectivity.py          # Network checks
│   ├── inventory.py             # System info
│   ├── recon.py                 # Port scanning
│   └── report.py                # Report generation
├── scripts/                     # Standalone Python modules
│   ├── reconnaissance_tests.py  # Network discovery
│   ├── vulnerability_scans.py   # Vuln assessment
│   ├── data_aggregator.py       # Log aggregation
│   ├── anomaly_detection.py     # ML anomaly detection
│   ├── threat_classification.py # ML threat classification
│   ├── sql_injection_test.py    # [ADMIN] Threat sim
│   ├── ddos_simulation.py       # [ADMIN] Stress test
│   └── distributed_controller.py# [ADMIN] Load test
├── logs/                        # Activity logs
├── reports/                     # Generated reports
└── open ai conversation/        # Vision documents
```

## 🔐 Security Features

- **Target Whitelisting**: Only authorized IPs can be scanned
- **Role-Based Access Control**: Admin/Student permissions
- **Audit Logging**: All operations logged
- **Educational Focus**: Safety guardrails built-in
- **No Offensive Capabilities**: Blue-team defensive tools only

## 🛠️ Direct Python Access

You can also use the toolkit directly via Python:

```bash
# Activate virtual environment
source .venv/bin/activate

# Use the CLI directly
python -m toolkit check --target example.com
python -m toolkit recon --scope 192.168.1.0/24 --consent
python -m toolkit inventory
python -m toolkit report
```

## 📊 Example Workflow

### For Students:
1. Run `./CyberSecToolKit.sh`
2. Login as `student`
3. Choose **Option 1** (Reconnaissance)
4. Enter authorized target IP
5. Choose **Option 5** (Generate Reports)
6. View results in `./reports/`

### For Admins:
1. Run `./CyberSecToolKit.sh`
2. Login as `admin`
3. Access all features including ML modules
4. Review logs for all user activity

## 🎓 Educational Use

This toolkit is designed for:
- Cybersecurity training courses
- Blue-team defensive skills practice
- NIST CSF and MITRE ATT&CK framework learning
- Hands-on security exercises
- Safe, controlled lab environments

## 🔧 Troubleshooting

### Missing Dependencies
```bash
# Install system dependencies (Ubuntu/Debian)
sudo apt-get install python3 python3-pip nmap

# Install Python packages
./CyberSecToolKit.sh
# Choose option 12: Install/Update Dependencies
```

### Permission Denied
```bash
chmod +x CyberSecToolKit.sh
chmod +x scripts/*.py
```

### Virtual Environment Issues
```bash
# Recreate venv
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 📚 Additional Resources

- Full vision in `open ai conversation/` folder
- README.md for project overview
- CyberMentorPlatform_README.md for detailed documentation

## 🎯 Next Steps

Want to enhance the toolkit? Check out:
- `open ai conversation/consolidated_cybersecurity_toolkit.md` for complete feature list
- README.md roadmap section for planned features
- Current implementation focuses on core functionality
- Web dashboard coming soon!

---

**Made with ❤️ for Educators and Students Worldwide**
