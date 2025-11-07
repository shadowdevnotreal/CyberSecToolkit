#!/bin/bash
# Quick setup script for optional enhancements

echo "🎨 Installing optional visual enhancements..."
echo ""

# Check OS
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    # Ubuntu/Debian
    if command -v apt-get &> /dev/null; then
        echo "Installing lolcat (rainbow colors)..."
        sudo apt-get update
        sudo apt-get install -y lolcat
    # Arch
    elif command -v pacman &> /dev/null; then
        echo "Installing lolcat..."
        sudo pacman -S lolcat
    # Fedora/RHEL
    elif command -v dnf &> /dev/null; then
        echo "Installing lolcat..."
        sudo dnf install -y lolcat
    fi
elif [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    if command -v brew &> /dev/null; then
        echo "Installing lolcat..."
        brew install lolcat
    else
        echo "Please install Homebrew first: https://brew.sh"
    fi
fi

# Verify installation
if command -v lolcat &> /dev/null; then
    echo ""
    echo "✅ lolcat installed successfully!" | lolcat
    echo ""
    echo "🌈 Now run ./CyberSecToolKit.sh to see RAINBOW EFFECTS!" | lolcat
else
    echo ""
    echo "❌ Could not install lolcat automatically"
    echo "Install manually with:"
    echo "  Ubuntu/Debian: sudo apt-get install lolcat"
    echo "  macOS: brew install lolcat"
    echo "  Or: gem install lolcat"
fi
