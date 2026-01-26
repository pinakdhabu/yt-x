# 🎥 YT-X Terminal Browser

**Cross-platform YouTube terminal browser for Windows & Mac**

Inspired by [Benexl/yt-x](https://github.com/Benexl/yt-x) - A powerful YouTube browser that runs entirely in your terminal, supporting Windows, macOS, and Linux.

## ✨ Features

- 🔍 **Video Search**: Search YouTube directly from your terminal
- 🔥 **Trending Videos**: Browse what's trending
- 📺 **Saved Channels**: Bookmark your favorite channels
- 💾 **Saved Videos**: Watch later functionality
- 📋 **Custom Playlists**: Create and manage playlists
- 🕒 **Watch History**: Track your viewing history
- ⚙️ **Configurable**: Customize player, quality, and more
- 📥 **Download Support**: Download videos and audio
- 🎵 **Audio Only Mode**: Listen to music without video
- 🚫 **SponsorBlock**: Skip sponsored segments automatically
- 🌐 **Cross-platform**: Works on Windows, macOS, and Linux

## 📥 Installation

### Prerequisites

Install these dependencies first:

1. **Python 3.7+** - [Download](https://www.python.org/downloads/)
2. **yt-dlp** - YouTube downloader
   ```bash
   # Windows
   pip install yt-dlp
   
   # Mac
   brew install yt-dlp
   
   # Linux
   pip3 install yt-dlp
   ```

3. **Video Player** (choose one):
   - **mpv** (recommended)
     - Windows: Download from [mpv.io](https://mpv.io/installation/)
     - Mac: `brew install mpv`
     - Linux: `sudo apt install mpv`
   
   - **VLC**
     - Download from [videolan.org](https://www.videolan.org/vlc/)

4. **ffmpeg** (optional but recommended)
   - Windows: [ffmpeg.org](https://ffmpeg.org/download.html)
   - Mac: `brew install ffmpeg`
   - Linux: `sudo apt install ffmpeg`

### Quick Install

#### Windows

```cmd
git clone https://github.com/pinakdhabu/yt-x.git
cd yt-x
install.bat
```

#### Mac / Linux

```bash
git clone https://github.com/pinakdhabu/yt-x.git
cd yt-x
chmod +x install.sh
./install.sh
```

### Manual Install

```bash
# Clone repository
git clone https://github.com/pinakdhabu/yt-x.git
cd yt-x

# Run directly
python yt_x.py

# Or make it executable (Mac/Linux)
chmod +x yt_x.py
./yt_x.py
```

## 🚀 Usage

### Basic Commands

```bash
# Launch the UI
yt-x

# Edit configuration
yt-x -e

# Change player
yt-x --player mpv
yt-x --player vlc

# Show version
yt-x -v

# Show help
yt-x --help
```

### Interactive Menu

Once launched, you'll see:

```
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║              🎥  YT-X Terminal Browser  🎥              ║
║                                                           ║
║          Windows & Mac YouTube Terminal Browser          ║
║                  Inspired by Benexl/yt-x                 ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝

────────────────────────────────────────────────────────────
Main Menu:
  [1]  🔍 Search Videos
  [2]  🔥 Trending Videos
  [3]  📺 Saved Channels
  [4]  💾 Saved Videos
  [5]  📋 Custom Playlists
  [6]  🕒 Watch History
  [7]  ⚙️  Settings
  [8]  📥 Download Video
  [9]  ℹ️  Check Dependencies
  [0]  ❌ Exit
────────────────────────────────────────────────────────────
```

## ⚙️ Configuration

Configuration file location:
- Windows: `C:\Users\<username>\.config\yt-x\config.json`
- Mac/Linux: `~/.config/yt-x/config.json`

### Default Configuration

```json
{
  "player": "mpv",
  "max_results": 20,
  "quality": "best",
  "download_path": "~/Downloads",
  "preferred_browser": "chrome",
  "use_sponsorblock": true,
  "audio_only": false
}
```

### Quality Options

- `best` - Best quality available
- `1080p` - Full HD
- `720p` - HD
- `480p` - SD
- `worst` - Lowest quality (saves bandwidth)

## 📁 File Structure

```
~/.config/yt-x/
├── config.json              # Configuration
├── history.json             # Watch history
├── saved_channels.json      # Bookmarked channels
├── saved_videos.json        # Saved for later
└── custom_playlists.json    # Your playlists
```

## 🎯 Features in Detail

### Search Videos
- Search by keywords
- View title, uploader, duration, views
- Play, save, or download results

### Saved Channels
- Bookmark favorite channels
- Quick access to channel content

### Saved Videos
- Watch later functionality
- Persistent across sessions

### Download Manager
- Download videos in various qualities
- Audio-only downloads (MP3)
- Automatic SponsorBlock integration

### Watch History
- Tracks last 100 videos watched
- Timestamps included

## 🔧 Advanced Usage

### MPV Configuration

Create `~/.config/mpv/mpv.conf`:

```conf
# Quality
ytdl-format=bestvideo[height<=1080]+bestaudio/best

# Hardware acceleration
hwdec=auto
vo=gpu

# Sponsorblock (requires mpv script)
# Download from: https://github.com/po5/mpv_sponsorblock
```

### VLC Configuration

VLC will use default settings. Configure through VLC's preferences.

### Environment Variables

```bash
# Set default editor (for config editing)
export EDITOR=nano  # or vim, code, notepad, etc.

# Set download path
export YT_X_DOWNLOAD_PATH="$HOME/Videos"
```

## 🐛 Troubleshooting

### "yt-dlp not found"
```bash
# Install yt-dlp
pip install yt-dlp

# Or update if already installed
pip install --upgrade yt-dlp
```

### "mpv/vlc not found"
- Ensure player is installed and in PATH
- On Windows, add installation directory to PATH
- Try alternative player: `yt-x --player vlc`

### Videos won't play
- Check internet connection
- Update yt-dlp: `pip install --upgrade yt-dlp`
- Try different quality setting

### Download errors
- Ensure ffmpeg is installed
- Check download path exists and is writable
- Verify disk space

## 🆚 Comparison with Original yt-x

| Feature | Benexl/yt-x | This (yt-x) |
|---------|-------------|-------------|
| Platform | Linux | Windows/Mac/Linux |
| UI | fzf/rofi | Terminal menu |
| Language | Bash | Python |
| Dependencies | Many (fzf, etc.) | Few (yt-dlp, player) |
| Image Preview | Yes (chafa) | No |
| Feed Access | Yes | Coming soon |
| Playlists | Yes | Basic |

## 🎯 Roadmap

- [ ] YouTube feed access
- [ ] Playlist management
- [ ] Channel exploration
- [ ] Subscription import
- [ ] Interactive selection (like fzf)
- [ ] Thumbnail preview support
- [ ] Live stream support
- [ ] Comments viewing
- [ ] Video recommendations

## 🤝 Contributing

Contributions welcome! Areas needing help:

1. Better UI/UX
2. Image preview support
3. More features from original yt-x
4. Bug fixes
5. Documentation improvements

## 📜 License

MIT License - see LICENSE file

## 🙏 Acknowledgments

- **Benexl** for the original [yt-x](https://github.com/Benexl/yt-x) that inspired this project
- **yt-dlp** team for amazing YouTube downloader
- **mpv** and **VLC** for excellent media players

## 👤 Author

**Pinak Dhabu**
- GitHub: [@pinakdhabu](https://github.com/pinakdhabu)
- Website: [pinakdhabu.github.io](https://pinakdhabu.github.io)
- Twitter: [@PinakDhabu](https://twitter.com/PinakDhabu)

## ⚠️ Disclaimer

This tool uses yt-dlp and is subject to YouTube's Terms of Service. Use responsibly and respect content creators.

---

⭐ **Star this repo if you find it useful!**

💡 **Got ideas?** Open an issue or submit a PR!

📢 **Check out the original**: [Benexl/yt-x](https://github.com/Benexl/yt-x)
