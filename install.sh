#!/bin/bash
# Cross-platform installation script for YT-X (Mac/Linux)

set -e

echo "Installing YT-X..."
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 not found. Please install Python 3.7+"
    exit 1
fi

echo "[1/5] Checking dependencies..."

# Check yt-dlp
if ! command -v yt-dlp &> /dev/null; then
    echo "Installing yt-dlp..."
    if command -v pip3 &> /dev/null; then
        pip3 install yt-dlp
    elif command -v brew &> /dev/null; then
        brew install yt-dlp
    else
        echo "Please install yt-dlp manually: https://github.com/yt-dlp/yt-dlp"
    fi
fi

# Check mpv
if ! command -v mpv &> /dev/null; then
    echo ""
    echo "Warning: mpv not found."
    echo "Install with: brew install mpv (Mac) or apt install mpv (Linux)"
    echo "Or install VLC instead"
fi

echo ""
echo "[2/5] Creating config directory..."
mkdir -p ~/.config/yt-x

echo "[3/5] Installing yt-x script..."
cp yt_x.py ~/.config/yt-x/yt_x.py
chmod +x ~/.config/yt-x/yt_x.py

echo "[4/5] Creating launcher..."
mkdir -p ~/.local/bin
cat > ~/.local/bin/yt-x << 'EOF'
#!/bin/bash
python3 ~/.config/yt-x/yt_x.py "$@"
EOF
chmod +x ~/.local/bin/yt-x

echo "[5/5] Setting up PATH..."
if [[ ":$PATH:" != *":$HOME/.local/bin:"* ]]; then
    echo ""
    echo "Add this to your ~/.bashrc or ~/.zshrc:"
    echo "export PATH=\"\$HOME/.local/bin:\$PATH\""
fi

echo ""
echo "================================================"
echo "  YT-X Installation Complete!"
echo "================================================"
echo ""
echo "To run: yt-x"
echo ""
echo "Note: Make sure ~/.local/bin is in your PATH"
echo ""
