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
echo "Usage: source .venv/bin/activate && python -m toolkit --help"
echo "   Or: ./CyberSecToolKit.sh (for interactive menu)"
