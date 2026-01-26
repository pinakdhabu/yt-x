# 🎥 YT-X Terminal

**Browse YouTube from your Windows terminal!**

A lightweight command-line YouTube browser that lets you search for videos and play them directly from your terminal.

## ✨ Features

- 🔍 **Search Videos**: Search YouTube directly from terminal
- 📺 **Browse Results**: View video titles, channels, and descriptions
- ▶️ **Quick Play**: Open videos in your default browser with a single keystroke
- 🎨 **Clean Interface**: Beautiful terminal UI with emojis
- ⚡ **Fast & Lightweight**: No heavy GUI, just terminal efficiency
- 🪟 **Windows Optimized**: Designed specifically for Windows terminals

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- Windows OS
- YouTube Data API key (free)

### Installation

1. **Clone the repository**:
```bash
git clone https://github.com/pinakdhabu/yt-x.git
cd yt-x
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Get YouTube API Key** (Free):
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project
   - Enable YouTube Data API v3
   - Create credentials (API Key)
   - Copy your API key

4. **Configure API Key**:
   - Open `yt_x.py`
   - Replace `YOUR_YOUTUBE_API_KEY_HERE` with your actual API key
   ```python
   API_KEY = "your_actual_api_key_here"
   ```

5. **Run the application**:
```bash
python yt_x.py
```

## 🎮 How to Use

1. **Start the application**:
   ```bash
   python yt_x.py
   ```

2. **Search for videos**:
   - Select option `[1]`
   - Enter your search query
   - Browse the results

3. **Play a video**:
   - Select option `[2]`
   - Enter the number of the video you want to watch
   - Video opens in your default browser

4. **Clear screen**:
   - Select option `[3]` to refresh the display

5. **Exit**:
   - Select option `[4]` or press `Ctrl+C`

## 📸 Screenshots

```
    ╔═══════════════════════════════════════════╗
    ║                                           ║
    ║           🎥  YT-X Terminal  🎥          ║
    ║                                           ║
    ║      YouTube Browser for Windows          ║
    ║                                           ║
    ╚═══════════════════════════════════════════╝

----------------------------------------------------------------------
Options:
  [1] 🔍 Search videos
  [2] ▶️  Play video (enter number from results)
  [3] 🔄 Clear screen
  [4] ❌ Exit
----------------------------------------------------------------------
```

## 🔑 Getting YouTube API Key (Detailed)

### Step 1: Create Google Cloud Project
1. Visit [Google Cloud Console](https://console.cloud.google.com/)
2. Click "Select a project" → "New Project"
3. Enter project name → Click "Create"

### Step 2: Enable YouTube Data API
1. Go to "APIs & Services" → "Library"
2. Search for "YouTube Data API v3"
3. Click on it → Click "Enable"

### Step 3: Create API Key
1. Go to "APIs & Services" → "Credentials"
2. Click "Create Credentials" → "API Key"
3. Copy your API key
4. (Optional) Click "Restrict Key" to secure it

### Step 4: Add to Application
1. Open `yt_x.py` in a text editor
2. Find the line: `API_KEY = "YOUR_YOUTUBE_API_KEY_HERE"`
3. Replace with: `API_KEY = "your_actual_key_here"`
4. Save the file

## 🛠️ Technology Stack

- **Language**: Python 3.7+
- **API**: YouTube Data API v3
- **Libraries**:
  - `google-api-python-client` - YouTube API integration
  - `webbrowser` - Open videos in browser
  - Built-in modules for terminal interface

## 📁 Project Structure

```
yt-x/
├── yt_x.py           # Main application
├── requirements.txt   # Python dependencies
├── .gitignore        # Git ignore file
└── README.md         # Documentation
```

## ⚙️ Configuration

### Modify Search Results Count
In `yt_x.py`, change:
```python
MAX_RESULTS = 10  # Change to desired number (max 50)
```

### Change API Key Location
For security, you can use environment variables:

```python
import os
API_KEY = os.getenv('YOUTUBE_API_KEY')
```

Then set in Windows:
```cmd
set YOUTUBE_API_KEY=your_api_key_here
```

## 🐛 Troubleshooting

### "API key not valid" error
- Ensure YouTube Data API v3 is enabled in Google Cloud Console
- Check if API key is correctly copied
- Verify no extra spaces in the API key string

### "Module not found" error
```bash
pip install --upgrade -r requirements.txt
```

### Videos not opening
- Check your default browser settings
- Ensure you have an active internet connection

## 🎯 Future Enhancements

- [ ] Download videos (with youtube-dl integration)
- [ ] View video statistics (views, likes)
- [ ] Create and manage playlists
- [ ] Watch history tracking
- [ ] Thumbnail preview in terminal (ASCII art)
- [ ] Audio-only playback option
- [ ] Trending videos section
- [ ] Channel subscription management

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📜 License

This project is open source and available under the MIT License.

## ⚠️ Disclaimer

This tool uses the YouTube Data API and is subject to YouTube's Terms of Service. Please use responsibly and respect YouTube's quota limits.

**Daily API Quota**: Free tier provides 10,000 units per day (approximately 100-300 searches).

## 👤 Author

**Pinak Dhabu**
- GitHub: [@pinakdhabu](https://github.com/pinakdhabu)
- Website: [pinakdhabu.github.io](https://pinakdhabu.github.io)
- Twitter: [@PinakDhabu](https://twitter.com/PinakDhabu)

## 🙏 Acknowledgments

- YouTube Data API v3 by Google
- Python community for excellent libraries
- All contributors and users

---

⭐ **Star this repo if you find it useful!**

💡 **Got ideas?** Open an issue or submit a PR!
