#!/usr/bin/env bash
# CyberSecToolKit - Main Interactive Menu System
# Educational Cybersecurity Training Platform
set -euo pipefail

# ============================================================================
# COLOR DEFINITIONS
# ============================================================================
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
MAGENTA='\033[0;35m'
CYAN='\033[0;36m'
WHITE='\033[1;37m'
BOLD='\033[1m'
DIM='\033[2m'
BLINK='\033[5m'
NC='\033[0m' # No Color

# ============================================================================
# CONFIGURATION
# ============================================================================
TOOLKIT_VERSION="2.0"
LOG_DIR="./logs"
REPORTS_DIR="./reports"
SCRIPTS_DIR="./scripts"
WEB_PORT=5000

# ============================================================================
# USER AUTHENTICATION
# ============================================================================
USER_ROLE=""
CURRENT_USER=""

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

# Calculate visible length (strip ANSI codes)
visible_len() {
    local text="$1"
    # Remove ANSI escape sequences
    local stripped=$(echo -e "$text" | sed 's/\x1b\[[0-9;]*[A-Za-z]//g')
    echo "${#stripped}"
}

# Pad string to width (accounting for ANSI codes)
pad_string() {
    local text="$1"
    local width="$2"
    local align="${3:-left}"

    local vis_len=$(visible_len "$text")
    local padding=$((width - vis_len))

    if [ $padding -le 0 ]; then
        echo "$text"
        return
    fi

    if [ "$align" = "center" ]; then
        local left=$((padding / 2))
        local right=$((padding - left))
        printf "%*s%s%*s" $left "" "$text" $right ""
    elif [ "$align" = "right" ]; then
        printf "%*s%s" $padding "" "$text"
    else
        printf "%s%*s" "$text" $padding ""
    fi
}

# Draw box line
draw_box_line() {
    local content="$1"
    local width="${2:-72}"
    local color="${3:-${CYAN}}"

    echo -e "${color}║${NC}$(pad_string "$content" $width)${color}║${NC}"
}

# Typewriter effect
typewriter() {
    local text="$1"
    local delay="${2:-0.03}"
    for ((i=0; i<${#text}; i++)); do
        echo -n "${text:$i:1}"
        sleep "$delay"
    done
    echo ""
}

# Glitch effect
glitch() {
    local text="$1"
    echo -e "${RED}${text}${NC}"
    sleep 0.05
    echo -e "${GREEN}${text}${NC}"
    sleep 0.05
    echo -e "${CYAN}${text}${NC}"
    sleep 0.05
}

# Matrix-style digital rain (enhanced)
matrix_rain() {
    echo -e "${GREEN}"
    for i in {1..5}; do
        echo "$(head /dev/urandom | tr -dc '01' | head -c 80)"
        sleep 0.08
    done
    echo -e "${NC}"
    sleep 0.2
}

# Logging function with colors
log_message() {
    local message="$1"
    local timestamp=$(date '+%Y-%m-%d %H:%M:%S')

    mkdir -p "$LOG_DIR"

    if [[ "$message" == *"Success"* ]] || [[ "$message" == *"completed"* ]]; then
        echo -e "${GREEN}[+]${NC} $message"
    elif [[ "$message" == *"Error"* ]] || [[ "$message" == *"Failed"* ]]; then
        echo -e "${RED}[-]${NC} $message"
    elif [[ "$message" == *"Warning"* ]]; then
        echo -e "${YELLOW}[!]${NC} $message"
    else
        echo -e "${CYAN}[*]${NC} $message"
    fi

    echo "$timestamp: $message" >> "$LOG_DIR/centralized.log"
}

# Loading bar
loading_bar() {
    local duration="${1:-2}"
    local width=50
    echo -n "["
    for ((i=0; i<=width; i++)); do
        echo -n "#"
        sleep $(echo "scale=4; $duration/$width" | bc)
    done
    echo "] Done!"
}

# ============================================================================
# ASCII ART BANNER
# ============================================================================
show_banner() {
    clear

    # Check if lolcat is available
    local HAS_LOLCAT=false
    if command -v lolcat &> /dev/null; then
        HAS_LOLCAT=true
    fi

    # Matrix rain effect
    if [ "$HAS_LOLCAT" = true ]; then
        matrix_rain | lolcat -f
    else
        matrix_rain
    fi

    # Glitch effect before banner
    echo -e "${RED}INITIALIZING...${NC}"
    sleep 0.1
    echo -e "${GREEN}LOADING SYSTEMS...${NC}"
    sleep 0.1
    echo -e "${CYAN}ACCESS GRANTED${NC}"
    sleep 0.3
    clear

    # Main banner - with lolcat if available
    if [ "$HAS_LOLCAT" = true ]; then
        cat << "EOF" | lolcat -f
 ██████╗██╗   ██╗██████╗ ███████╗██████╗ ███████╗███████╗ ██████╗
██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗██╔════╝██╔════╝██╔════╝
██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝███████╗█████╗  ██║
██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗╚════██║██╔══╝  ██║
╚██████╗   ██║   ██████╔╝███████╗██║  ██║███████║███████╗╚██████╗
 ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝ ╚═════╝

████████╗ ██████╗  ██████╗ ██╗     ██╗  ██╗██╗████████╗
╚══██╔══╝██╔═══██╗██╔═══██╗██║     ██║ ██╔╝██║╚══██╔══╝
   ██║   ██║   ██║██║   ██║██║     █████╔╝ ██║   ██║
   ██║   ██║   ██║██║   ██║██║     ██╔═██╗ ██║   ██║
   ██║   ╚██████╔╝╚██████╔╝███████╗██║  ██╗██║   ██║
   ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝╚═╝  ╚═╝╚═╝   ╚═╝
EOF
    else
        echo -e "${CYAN}"
        cat << "EOF"
 ██████╗██╗   ██╗██████╗ ███████╗██████╗ ███████╗███████╗ ██████╗
██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗██╔════╝██╔════╝██╔════╝
██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝███████╗█████╗  ██║
██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗╚════██║██╔══╝  ██║
╚██████╗   ██║   ██████╔╝███████╗██║  ██║███████║███████╗╚██████╗
 ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝ ╚═════╝

████████╗ ██████╗  ██████╗ ██╗     ██╗  ██╗██╗████████╗
╚══██╔══╝██╔═══██╗██╔═══██╗██║     ██║ ██╔╝██║╚══██╔══╝
   ██║   ██║   ██║██║   ██║██║     █████╔╝ ██║   ██║
   ██║   ██║   ██║██║   ██║██║     ██╔═██╗ ██║   ██║
   ██║   ╚██████╔╝╚██████╔╝███████╗██║  ██╗██║   ██║
   ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝╚═╝  ╚═╝╚═╝   ╚═╝
EOF
        echo -e "${NC}"
    fi

    sleep 0.3

    # Typewriter effect for version
    typewriter "    Loading CyberSecToolKit v${TOOLKIT_VERSION}..." 0.05
    echo ""
    sleep 0.2

    # Info section - ANSI-aware alignment
    local box_width=72
    echo -e "${GREEN}╔$(printf '═%.0s' $(seq 1 $box_width))╗${NC}"
    draw_box_line "   ${BOLD}Educational Cybersecurity Training Platform v${TOOLKIT_VERSION}${NC}" $box_width "${GREEN}"
    draw_box_line "   ${DIM}Red Team, Blue Team, Purple Team - We Don't Discriminate!${NC}" $box_width "${GREEN}"
    echo -e "${GREEN}╚$(printf '═%.0s' $(seq 1 $box_width))╝${NC}"
    echo ""

    # Animated loading
    echo -ne "${CYAN}[*] Initializing toolkit... ${NC}"
    loading_bar 1

    echo -e "${GREEN}[+] System Ready${NC}"
    echo ""
    sleep 0.5
}

# ============================================================================
# AUTHENTICATION SYSTEM
# ============================================================================
authenticate_user() {
    clear
    echo -e "${CYAN}"
    cat << "EOF"
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║              🔐  AUTHENTICATION REQUIRED  🔐              ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
EOF
    echo -e "${NC}"

    echo -e "${YELLOW}Available Credentials:${NC}"
    echo -e "${DIM}  Admin:   admin/admin_password${NC}"
    echo -e "${DIM}  Student: student/student_password${NC}"
    echo ""

    read -p "$(echo -e ${CYAN}Username:${NC} )" username
    read -s -p "$(echo -e ${CYAN}Password:${NC} )" password
    echo ""

    case $username in
        "admin")
            if [[ "$password" == "admin_password" ]]; then
                USER_ROLE="admin"
                CURRENT_USER="admin"
                echo -e "${GREEN}[+] Admin access granted${NC}"
                log_message "Admin login successful: $CURRENT_USER"
                sleep 1
            else
                echo -e "${RED}[-] Authentication failed${NC}"
                log_message "Failed login attempt for admin"
                exit 1
            fi
            ;;
        student*)
            if [[ "$password" == "student_password" ]]; then
                USER_ROLE="student"
                CURRENT_USER="$username"
                echo -e "${GREEN}[+] Student access granted${NC}"
                log_message "Student login successful: $CURRENT_USER"
                sleep 1
            else
                echo -e "${RED}[-] Authentication failed${NC}"
                log_message "Failed login attempt for $username"
                exit 1
            fi
            ;;
        *)
            echo -e "${RED}[-] Unknown user${NC}"
            log_message "Unknown user attempt: $username"
            exit 1
            ;;
    esac
}

# ============================================================================
# DEPENDENCY CHECKS
# ============================================================================
check_dependencies() {
    local missing_deps=()

    echo -e "${CYAN}[*] Checking dependencies...${NC}"

    # Check Python
    if ! command -v python3 &> /dev/null; then
        missing_deps+=("python3")
    fi

    # Check pip
    if ! command -v pip3 &> /dev/null; then
        missing_deps+=("pip3")
    fi

    # Check nmap (optional)
    if ! command -v nmap &> /dev/null; then
        echo -e "${YELLOW}[!] Warning: nmap not installed (optional)${NC}"
    fi

    # Check virtual environment
    if [[ ! -d ".venv" ]]; then
        echo -e "${YELLOW}[!] Virtual environment not found${NC}"
        read -p "Create virtual environment now? (y/n): " create_venv
        if [[ "$create_venv" == "y" ]]; then
            install_dependencies
        fi
    fi

    if [ ${#missing_deps[@]} -eq 0 ]; then
        echo -e "${GREEN}[+] All required dependencies installed${NC}"
    else
        echo -e "${RED}[-] Missing dependencies: ${missing_deps[*]}${NC}"
        echo -e "${YELLOW}[!] Please install missing dependencies first${NC}"
        exit 1
    fi
}

# ============================================================================
# INSTALLATION FUNCTIONS
# ============================================================================
install_dependencies() {
    log_message "Starting dependency installation..."

    echo -e "${CYAN}[*] Creating virtual environment...${NC}"
    python3 -m venv .venv

    echo -e "${CYAN}[*] Activating virtual environment...${NC}"
    source .venv/bin/activate

    echo -e "${CYAN}[*] Upgrading pip...${NC}"
    pip install --upgrade pip

    echo -e "${CYAN}[*] Installing Python packages...${NC}"
    pip install -r requirements.txt

    echo -e "${GREEN}[+] Installation complete!${NC}"
    log_message "Dependency installation completed successfully"
}

# ============================================================================
# CORE FUNCTIONALITY FUNCTIONS
# ============================================================================

run_reconnaissance_tests() {
    log_message "Starting reconnaissance tests..."

    echo -e "${CYAN}"
    echo "╔═══════════════════════════════════════════════════════════╗"
    echo "║           🔍  RECONNAISSANCE TESTING MODULE  🔍           ║"
    echo "╚═══════════════════════════════════════════════════════════╝"
    echo -e "${NC}"

    echo ""
    echo -e "${GREEN}Choose test type:${NC}"
    echo -e "  ${GREEN}1.${NC} Quick Connectivity Test"
    echo -e "  ${GREEN}2.${NC} Full Network Reconnaissance (nmap)"
    echo ""
    read -p "Select option [1-2]: " recon_type

    read -p "Enter target IP for reconnaissance: " target_ip

    case $recon_type in
        1)
            echo -e "${CYAN}[*] Running connectivity test on $target_ip...${NC}"
            python3 "$SCRIPTS_DIR/connectivity_test.py" "$target_ip"
            ;;
        2)
            echo -e "${CYAN}[*] Running full reconnaissance on $target_ip...${NC}"
            python3 "$SCRIPTS_DIR/reconnaissance_tests.py" "$target_ip"
            ;;
        *)
            echo -e "${RED}[-] Invalid option${NC}"
            return
            ;;
    esac

    echo -e "${GREEN}[+] Reconnaissance completed${NC}"
    log_message "Reconnaissance completed on $target_ip"
}

run_vulnerability_scans() {
    log_message "Starting vulnerability scan..."

    echo -e "${CYAN}"
    echo "╔═══════════════════════════════════════════════════════════╗"
    echo "║        🔒  VULNERABILITY SCANNING MODULE  🔒              ║"
    echo "╚═══════════════════════════════════════════════════════════╝"
    echo -e "${NC}"

    read -p "Enter target IP: " target_ip

    echo "Select scan type:"
    echo "  1. Basic Scan"
    echo "  2. Aggressive Scan"
    read -p "Choice [1-2]: " scan_choice

    case $scan_choice in
        1) scan_type='basic' ;;
        2)
            if [[ "$USER_ROLE" == "admin" ]]; then
                scan_type='aggressive'
            else
                echo -e "${RED}[-] Aggressive scans require admin privileges${NC}"
                return
            fi
            ;;
        *) echo -e "${RED}[-] Invalid choice${NC}"; return ;;
    esac

    echo -e "${CYAN}[*] Running $scan_type scan on $target_ip...${NC}"
    python3 "$SCRIPTS_DIR/vulnerability_scans.py" "$target_ip" "$scan_type"

    echo -e "${GREEN}[+] Vulnerability scan completed${NC}"
    log_message "Vulnerability scan ($scan_type) completed on $target_ip"
}

simulate_threats() {
    if [[ "$USER_ROLE" != "admin" ]]; then
        echo -e "${RED}[-] Threat simulation requires admin privileges${NC}"
        log_message "Unauthorized threat simulation attempt by $CURRENT_USER"
        return
    fi

    echo -e "${YELLOW}"
    echo "╔═══════════════════════════════════════════════════════════╗"
    echo "║         ⚠️   THREAT SIMULATION MODULE  ⚠️                 ║"
    echo "║            (ADMIN ACCESS REQUIRED)                        ║"
    echo "╚═══════════════════════════════════════════════════════════╝"
    echo -e "${NC}"

    echo "Available Simulations:"
    echo "  a. SQL Injection Test"
    echo "  b. DDoS Simulation"
    read -p "Choose [a/b]: " threat_choice

    case $threat_choice in
        a)
            log_message "Starting SQL injection test (admin: $CURRENT_USER)"
            python3 "$SCRIPTS_DIR/sql_injection_test.py"
            ;;
        b)
            log_message "Starting DDoS simulation (admin: $CURRENT_USER)"
            python3 "$SCRIPTS_DIR/ddos_simulation.py"
            ;;
        *)
            echo -e "${RED}[-] Invalid choice${NC}"
            ;;
    esac
}

run_stress_tests() {
    if [[ "$USER_ROLE" != "admin" ]]; then
        echo -e "${RED}[-] Stress testing requires admin privileges${NC}"
        return
    fi

    log_message "Starting adaptive stress test..."
    echo -e "${CYAN}[*] Running adaptive stress test...${NC}"
    python3 "$SCRIPTS_DIR/distributed_controller.py"
    echo -e "${GREEN}[+] Stress test completed${NC}"
}

generate_reports() {
    log_message "Generating comprehensive report..."

    echo -e "${CYAN}"
    echo "╔═══════════════════════════════════════════════════════════╗"
    echo "║           📊  REPORT GENERATION MODULE  📊               ║"
    echo "╚═══════════════════════════════════════════════════════════╝"
    echo -e "${NC}"

    echo -e "${CYAN}[*] Aggregating logs and generating HTML report...${NC}"
    python3 "$SCRIPTS_DIR/generate_reports.py"

    if [ $? -eq 0 ]; then
        echo -e "${GREEN}[+] Reports generated in $REPORTS_DIR${NC}"
        log_message "Reports generated successfully"
    else
        echo -e "${RED}[-] Report generation failed${NC}"
        log_message "Report generation failed"
    fi
}

anomaly_detection() {
    if [[ "$USER_ROLE" != "admin" ]]; then
        echo -e "${RED}[-] ML features require admin privileges${NC}"
        return
    fi

    log_message "Running anomaly detection..."
    echo -e "${CYAN}[*] Running ML-based anomaly detection...${NC}"
    python3 "$SCRIPTS_DIR/anomaly_detection.py"
    echo -e "${GREEN}[+] Anomaly detection completed${NC}"
}

threat_classification() {
    if [[ "$USER_ROLE" != "admin" ]]; then
        echo -e "${RED}[-] ML features require admin privileges${NC}"
        return
    fi

    log_message "Running threat classification..."
    echo -e "${CYAN}[*] Running ML-based threat classification...${NC}"
    python3 "$SCRIPTS_DIR/threat_classification.py"
    echo -e "${GREEN}[+] Threat classification completed${NC}"
}

aggregate_data() {
    log_message "Data management menu accessed"

    echo -e "${CYAN}"
    echo "╔═══════════════════════════════════════════════════════════╗"
    echo "║            📊  DATA MANAGEMENT MODULE  📊                ║"
    echo "╚═══════════════════════════════════════════════════════════╝"
    echo -e "${NC}"

    echo ""
    echo -e "${GREEN}Data Operations:${NC}"
    echo -e "  ${GREEN}1.${NC} Aggregate Existing Logs"
    echo -e "  ${GREEN}2.${NC} Generate Synthetic Training Data"
    echo -e "  ${GREEN}3.${NC} Create Visualizations from Data"
    echo -e "  ${GREEN}4.${NC} Run All (Aggregate + Generate + Visualize)"
    echo ""
    read -p "Select option [1-4]: " data_choice

    case $data_choice in
        1)
            echo -e "${CYAN}[*] Aggregating logs into dataset...${NC}"
            python3 "$SCRIPTS_DIR/data_aggregator.py"
            echo -e "${GREEN}[+] Data aggregation complete${NC}"
            ;;
        2)
            echo -e "${CYAN}[*] Generating synthetic training data...${NC}"
            python3 "$SCRIPTS_DIR/generate_training_data.py"
            ;;
        3)
            echo -e "${CYAN}[*] Creating visualizations...${NC}"
            python3 "$SCRIPTS_DIR/generate_visualizations.py"
            ;;
        4)
            echo -e "${CYAN}[*] Running complete data pipeline...${NC}"
            echo -e "${CYAN}[1/3] Aggregating logs...${NC}"
            python3 "$SCRIPTS_DIR/data_aggregator.py"
            echo -e "${CYAN}[2/3] Generating training data...${NC}"
            python3 "$SCRIPTS_DIR/generate_training_data.py"
            echo -e "${CYAN}[3/3] Creating visualizations...${NC}"
            python3 "$SCRIPTS_DIR/generate_visualizations.py"
            echo -e "${GREEN}[+] Complete pipeline finished!${NC}"
            ;;
        *)
            echo -e "${RED}[-] Invalid option${NC}"
            return
            ;;
    esac

    log_message "Data operation completed: option $data_choice"
}

launch_web_dashboard() {
    log_message "Launching web dashboard..."

    echo -e "${CYAN}"
    echo "╔═══════════════════════════════════════════════════════════╗"
    echo "║            🌐  LAUNCHING WEB DASHBOARD  🌐               ║"
    echo "╚═══════════════════════════════════════════════════════════╝"
    echo -e "${NC}"

    echo -e "${GREEN}[+] Starting Flask server on port $WEB_PORT...${NC}"
    echo -e "${CYAN}[*] Access at: http://localhost:$WEB_PORT${NC}"

    # Start Flask server in background
    python3 web/gui_server.py &
    FLASK_PID=$!

    echo -e "${CYAN}[*] Waiting for server to start...${NC}"
    sleep 3

    # Auto-open browser based on platform
    WEB_URL="http://localhost:$WEB_PORT"

    if grep -qi microsoft /proc/version 2>/dev/null; then
        # WSL - use Windows browser
        echo -e "${GREEN}[+] Opening browser (WSL detected)...${NC}"
        cmd.exe /c start "$WEB_URL" 2>/dev/null || \
        powershell.exe -Command "Start-Process '$WEB_URL'" 2>/dev/null || \
        echo -e "${YELLOW}[!] Could not auto-open browser. Please open manually: $WEB_URL${NC}"
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        echo -e "${GREEN}[+] Opening browser (macOS)...${NC}"
        open "$WEB_URL" 2>/dev/null || \
        echo -e "${YELLOW}[!] Could not auto-open browser. Please open manually: $WEB_URL${NC}"
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        # Linux
        echo -e "${GREEN}[+] Opening browser (Linux)...${NC}"
        xdg-open "$WEB_URL" 2>/dev/null || \
        sensible-browser "$WEB_URL" 2>/dev/null || \
        echo -e "${YELLOW}[!] Could not auto-open browser. Please open manually: $WEB_URL${NC}"
    else
        echo -e "${YELLOW}[!] Platform not detected. Please open manually: $WEB_URL${NC}"
    fi

    echo ""
    echo -e "${GREEN}[+] Web dashboard is running!${NC}"
    echo -e "${CYAN}[*] Press Ctrl+C to stop the server${NC}"
    echo ""

    # Wait for Flask process
    wait $FLASK_PID
}

view_logs() {
    log_message "Viewing centralized logs"

    echo -e "${CYAN}"
    echo "╔═══════════════════════════════════════════════════════════╗"
    echo "║              📋  CENTRALIZED LOGS  📋                     ║"
    echo "╚═══════════════════════════════════════════════════════════╝"
    echo -e "${NC}"

    if [[ -f "$LOG_DIR/centralized.log" ]]; then
        tail -n 50 "$LOG_DIR/centralized.log"
    else
        echo -e "${YELLOW}[!] No logs found${NC}"
    fi

    echo ""
    read -p "Press Enter to continue..."
}

system_configuration() {
    echo -e "${CYAN}"
    echo "╔═══════════════════════════════════════════════════════════╗"
    echo "║           ⚙️   SYSTEM CONFIGURATION  ⚙️                   ║"
    echo "╚═══════════════════════════════════════════════════════════╝"
    echo -e "${NC}"

    echo "Configuration Options:"
    echo "  1. View current settings"
    echo "  2. Check system inventory"
    echo "  3. Test connectivity"
    read -p "Choice [1-3]: " config_choice

    case $config_choice in
        1)
            echo -e "${CYAN}Current User:${NC} $CURRENT_USER"
            echo -e "${CYAN}Role:${NC} $USER_ROLE"
            echo -e "${CYAN}Log Directory:${NC} $LOG_DIR"
            echo -e "${CYAN}Reports Directory:${NC} $REPORTS_DIR"
            ;;
        2)
            python3 -m toolkit inventory
            ;;
        3)
            read -p "Enter target to test: " test_target
            python3 -m toolkit check --target "$test_target"
            ;;
        *)
            echo -e "${RED}[-] Invalid choice${NC}"
            ;;
    esac

    read -p "Press Enter to continue..."
}

# ============================================================================
# MAIN MENU
# ============================================================================
main_menu() {
    while true; do
        clear
        local box_width=66

        echo -e "${CYAN}╔$(printf '═%.0s' $(seq 1 $box_width))╗${NC}"
        draw_box_line "             ${BOLD}CyberSecToolKit v${TOOLKIT_VERSION} - Main Menu${NC}" $box_width "${CYAN}"

        local user_info="              ${DIM}User: ${CURRENT_USER} | Role: ${USER_ROLE}${NC}"
        draw_box_line "$user_info" $box_width "${CYAN}"

        echo -e "${CYAN}╚$(printf '═%.0s' $(seq 1 $box_width))╝${NC}"
        echo ""

        echo -e "${GREEN} 1.${NC} 🔍  Run Reconnaissance Tests"
        echo -e "${GREEN} 2.${NC} 🔒  Run Vulnerability Scans"
        echo -e "${YELLOW} 3.${NC} 🎯  Simulate Threats ${RED}[ADMIN ONLY]${NC}"
        echo -e "${YELLOW} 4.${NC} 💪  Run Stress Tests ${RED}[ADMIN ONLY]${NC}"
        echo -e "${GREEN} 5.${NC} 📊  Generate Reports & Analytics"
        echo -e "${YELLOW} 6.${NC} 🤖  Run Anomaly Detection (ML) ${RED}[ADMIN ONLY]${NC}"
        echo -e "${YELLOW} 7.${NC} 🧠  Run Threat Classification (ML) ${RED}[ADMIN ONLY]${NC}"
        echo -e "${GREEN} 8.${NC} 📈  Data Management & Visualization"
        echo -e "${BLUE} 9.${NC} 🌐  Launch Web Dashboard"
        echo -e "${GREEN}10.${NC} 📋  View Centralized Logs"
        echo -e "${BLUE}11.${NC} ⚙️   System Configuration"
        echo -e "${BLUE}12.${NC} 🛠️   Install/Update Dependencies"
        echo -e "${RED}13.${NC} ❌  Exit"

        echo ""
        echo -e "${CYAN}╔$(printf '═%.0s' $(seq 1 $box_width))╗${NC}"
        read -p "$(echo -e ${BOLD}Choose option [1-13]:${NC} )" choice
        echo ""

        case $choice in
            1) run_reconnaissance_tests ;;
            2) run_vulnerability_scans ;;
            3) simulate_threats ;;
            4) run_stress_tests ;;
            5) generate_reports ;;
            6) anomaly_detection ;;
            7) threat_classification ;;
            8) aggregate_data ;;
            9) launch_web_dashboard ;;
            10) view_logs ;;
            11) system_configuration ;;
            12) install_dependencies ;;
            13)
                echo -e "${CYAN}[*] Shutting down toolkit...${NC}"
                log_message "User logout: $CURRENT_USER"
                echo -e "${GREEN}[+] Goodbye!${NC}"
                exit 0
                ;;
            *)
                echo -e "${RED}[-] Invalid option. Please choose 1-13.${NC}"
                sleep 2
                ;;
        esac

        echo ""
        read -p "Press Enter to return to main menu..."
    done
}

# ============================================================================
# MAIN EXECUTION
# ============================================================================
main() {
    # Create necessary directories
    mkdir -p "$LOG_DIR" "$REPORTS_DIR"

    # Show epic banner
    show_banner

    # Authenticate user
    authenticate_user

    # Check dependencies
    check_dependencies

    # Launch main menu
    main_menu
}

# Run main function
main
