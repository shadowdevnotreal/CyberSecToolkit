#!/usr/bin/env bash
# One-time fix for line endings on WSL

echo "🔧 Fixing line endings permanently..."

# Disable git autocrlf locally
git config core.autocrlf false
echo "✅ Disabled core.autocrlf"

# Re-checkout all files to apply .gitattributes
echo "🔄 Re-checking out files with correct line endings..."
rm .git/index
git reset
echo "✅ Index reset"

# Fix all shell scripts explicitly
echo "🔧 Fixing shell scripts..."
for file in $(find . -name "*.sh" -type f); do
    dos2unix "$file" 2>/dev/null || sed -i 's/\r$//' "$file"
done

echo "✅ All line endings fixed!"
echo ""
echo "Now run: ./CyberSecToolKit.sh"
