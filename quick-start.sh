#!/usr/bin/env bash
# CyberSecToolKit - Quick Start Script
# One-command setup and launch

set -euo pipefail

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
BOLD='\033[1m'
NC='\033[0m' # No Color

echo -e "${CYAN}${BOLD}"
cat << "EOF"
═══════════════════════════════════════════════════════════════════════════════
   ____      __               ____           ______            __ __ _ __
  / ___|   _/ /_  ___  _ __  / ___|  ___  __|_   _|__   ___  | | | / / / |_
 | |  | | | | '_ \/ _ \| '__| \___ \ / _ \/ _| | |/ _ \ / _ \ | | |/ /| | __|
 | |__| |_| | |_) | __/| |     ___) |  __/ (__| | | (_) | (_) || |   < | | |_
  \____\__, |_.__/ \___||_|    |____/ \___\___|_|_|\___/ \___/ |_|_|\_\|_|\__|
       |___/

═══════════════════════════════════════════════════════════════════════════════
           Professional Offensive Security Platform - Quick Start
═══════════════════════════════════════════════════════════════════════════════
EOF
echo -e "${NC}"

echo -e "${YELLOW}${BOLD}⚠️  LEGAL WARNING ⚠️${NC}"
echo -e "${YELLOW}This is a professional offensive security toolkit.${NC}"
echo -e "${YELLOW}You MUST have written authorization before testing any target.${NC}"
echo -e "${YELLOW}Unauthorized access to computer systems is ILLEGAL.${NC}"
echo ""

read -p "I understand and have proper authorization [y/N]: " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo -e "${RED}Setup cancelled - authorization not confirmed${NC}"
    exit 1
fi

echo ""
echo -e "${CYAN}${BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${CYAN}${BOLD}  STEP 1: SYSTEM CHECK${NC}"
echo -e "${CYAN}${BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

# Check Python
echo -n "[*] Checking Python 3... "
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
    echo -e "${GREEN}✓${NC} Found Python $PYTHON_VERSION"
else
    echo -e "${RED}✗${NC} Python 3 not found!"
    echo -e "${YELLOW}Install with: apt-get install python3 python3-pip${NC}"
    exit 1
fi

# Check nmap
echo -n "[*] Checking nmap... "
if command -v nmap &> /dev/null; then
    echo -e "${GREEN}✓${NC} Found"
else
    echo -e "${YELLOW}!${NC} Not found (optional but recommended)"
    echo -e "    Install with: ${BLUE}apt-get install nmap${NC}"
fi

# Check docker
echo -n "[*] Checking Docker... "
if command -v docker &> /dev/null; then
    echo -e "${GREEN}✓${NC} Found"
else
    echo -e "${YELLOW}!${NC} Not found (optional for container deployment)"
    echo -e "    Install from: ${BLUE}https://docs.docker.com/get-docker/${NC}"
fi

echo ""
echo -e "${CYAN}${BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${CYAN}${BOLD}  STEP 2: DEPENDENCIES${NC}"
echo -e "${CYAN}${BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

echo "[*] Installing Python dependencies..."
pip3 install --quiet --upgrade pip 2>/dev/null || true
pip3 install --quiet -r requirements.txt 2>&1 | grep -E "(Successfully|Requirement)" || true
echo -e "${GREEN}✓${NC} Python packages installed"

echo ""
echo -e "${CYAN}${BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${CYAN}${BOLD}  STEP 3: CONFIGURATION${NC}"
echo -e "${CYAN}${BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

if [ ! -f "config.yaml" ]; then
    echo -e "${YELLOW}⚠️  No configuration file found${NC}"
    echo ""
    echo "Choose configuration method:"
    echo "  1) ${BOLD}Interactive Setup Wizard${NC} (recommended) - Smart IP detection, API key validation"
    echo "  2) Copy example file - Manual configuration"
    echo "  3) Skip - I'll configure later"
    echo ""
    read -p "Your choice [1/2/3]: " -n 1 -r SETUP_CHOICE
    echo ""
    echo ""

    case $SETUP_CHOICE in
        1)
            echo -e "${GREEN}[*] Launching Interactive Setup Wizard...${NC}"
            echo ""
            python3 scripts/setup_wizard.py
            ;;
        2)
            echo -e "${GREEN}[*] Copying example configuration...${NC}"
            cp config.yaml.example config.yaml
            echo -e "${YELLOW}[!] Please edit config.yaml and add your API keys${NC}"
            echo -e "${YELLOW}[!] Recommended: Run 'python3 scripts/setup_wizard.py' later${NC}"
            ;;
        3)
            echo -e "${YELLOW}[!] Skipping configuration${NC}"
            echo -e "${YELLOW}[!] Run 'python3 scripts/setup_wizard.py' before using the toolkit${NC}"
            ;;
        *)
            echo -e "${YELLOW}[!] Invalid choice, copying example file...${NC}"
            cp config.yaml.example config.yaml
            ;;
    esac
else
    echo -e "${GREEN}✓${NC} Configuration file already exists: config.yaml"
    echo -e "    To reconfigure, run: ${BLUE}python3 scripts/setup_wizard.py${NC}"
fi

echo ""
echo -e "${CYAN}${BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${CYAN}${BOLD}  STEP 4: READY TO LAUNCH${NC}"
echo -e "${CYAN}${BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

echo -e "${GREEN}${BOLD}✓✓✓ CyberSecToolKit is ready!${NC}"
echo ""
echo "What would you like to do?"
echo ""
echo "  1) ${BOLD}Start Web Dashboard${NC} - Launch browser-based SOC interface (recommended)"
echo "  2) ${BOLD}Test Safe Targets${NC} - Verify connectivity to authorized practice targets"
echo "  3) ${BOLD}Interactive Menu${NC} - Classic CLI menu with all tools"
echo "  4) ${BOLD}Run Specific Tool${NC} - Execute a security tool directly"
echo "  5) Exit"
echo ""
read -p "Your choice [1-5]: " -n 1 -r LAUNCH_CHOICE
echo ""
echo ""

case $LAUNCH_CHOICE in
    1)
        echo -e "${GREEN}[*] Starting Web Dashboard...${NC}"
        echo ""
        echo -e "${CYAN}${BOLD}Access the dashboard at:${NC} ${BLUE}http://localhost:5000${NC}"
        echo -e "${CYAN}${BOLD}Default credentials:${NC} Check your config.yaml"
        echo ""
        echo -e "${YELLOW}Press Ctrl+C to stop the server${NC}"
        echo ""
        sleep 2
        python3 web/gui_server.py
        ;;
    2)
        echo -e "${GREEN}[*] Testing Safe Targets...${NC}"
        echo ""
        python3 scripts/test_safe_targets.py
        ;;
    3)
        echo -e "${GREEN}[*] Launching Interactive Menu...${NC}"
        echo ""
        ./CyberSecToolKit.sh
        ;;
    4)
        echo -e "${GREEN}Available tools:${NC}"
        echo "  • reconnaissance_tests.py - Network reconnaissance"
        echo "  • vulnerability_scans.py - Vulnerability scanning"
        echo "  • groq_analysis.py - AI-powered analysis"
        echo "  • generate_reports.py - Report generation"
        echo ""
        echo "Example: python3 scripts/reconnaissance_tests.py --target scanme.nmap.org"
        ;;
    5)
        echo -e "${YELLOW}[*] Exiting - toolkit ready when you need it${NC}"
        ;;
    *)
        echo -e "${YELLOW}[!] Invalid choice${NC}"
        ;;
esac

echo ""
echo -e "${CYAN}${BOLD}═══════════════════════════════════════════════════════════════════════════════${NC}"
echo -e "${CYAN}${BOLD}  Quick Reference:${NC}"
echo -e "${CYAN}${BOLD}═══════════════════════════════════════════════════════════════════════════════${NC}"
echo ""
echo -e "  Setup:        ${BLUE}python3 scripts/setup_wizard.py${NC}"
echo -e "  Web Dashboard: ${BLUE}python3 web/gui_server.py${NC}"
echo -e "  Test Targets:  ${BLUE}python3 scripts/test_safe_targets.py${NC}"
echo -e "  CLI Menu:      ${BLUE}./CyberSecToolKit.sh${NC}"
echo ""
echo -e "${YELLOW}${BOLD}⚠️  Remember: Only test authorized targets!${NC}"
echo ""
