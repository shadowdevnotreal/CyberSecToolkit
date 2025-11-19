#!/usr/bin/env bash
set -euo pipefail

echo "🚀 CyberSecToolKit Installation"
echo "================================"
echo ""

# Create virtual environment
if [ ! -d ".venv" ]; then
  echo "[*] Creating virtual environment..."
  python3 -m venv .venv
fi

# Activate and install Python packages
echo "[*] Installing Python dependencies..."
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "✅ Python environment ready!"
echo ""

# Install lolcat for rainbow effects (optional)
echo "[*] Checking for lolcat (rainbow effects)..."
if ! command -v lolcat &> /dev/null; then
    echo "[!] lolcat not found - installing for EPIC rainbow effects..."

    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        if command -v apt-get &> /dev/null; then
            sudo apt-get update && sudo apt-get install -y lolcat
        elif command -v gem &> /dev/null; then
            gem install lolcat
        fi
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        if command -v brew &> /dev/null; then
            brew install lolcat
        fi
    fi

    if command -v lolcat &> /dev/null; then
        echo "✅ lolcat installed - RAINBOW MODE ACTIVATED! 🌈"
    else
        echo "[!] Could not auto-install lolcat (optional)"
        echo "    Install manually: sudo apt-get install lolcat"
    fi
else
    echo "✅ lolcat already installed - RAINBOW MODE READY! 🌈"
fi

echo ""
echo "✅ Installation complete!"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  NEXT STEPS:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Check if config.yaml exists
if [ ! -f "config.yaml" ]; then
    echo "⚠️  Configuration not found!"
    echo ""
    echo "Run the interactive setup wizard to configure the toolkit:"
    echo "  👉 python3 scripts/setup_wizard.py"
    echo ""
    echo "Or copy the example configuration:"
    echo "  cp config.yaml.example config.yaml"
    echo "  # Then edit config.yaml with your API keys and settings"
    echo ""
else
    echo "✅ Configuration file found: config.yaml"
    echo ""
fi

echo "Quick Start:"
echo "  • Run setup wizard:   python3 scripts/setup_wizard.py"
echo "  • Start web dashboard: python3 web/gui_server.py"
echo "  • Test safe targets:   python3 scripts/test_safe_targets.py"
echo "  • Interactive menu:    ./CyberSecToolKit.sh"
echo ""
echo "⚠️  LEGAL WARNING: Only test authorized targets!"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
