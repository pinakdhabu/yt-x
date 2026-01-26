#!/usr/bin/env python3
"""
YT-X: Cross-platform YouTube Terminal Browser
Inspired by Benexl/yt-x - Windows & Mac compatible version
"""

import os
import sys
import json
import subprocess
import re
from pathlib import Path
from typing import List, Dict, Optional
import argparse

# Configuration
CONFIG_DIR = Path.home() / ".config" / "yt-x"
CONFIG_FILE = CONFIG_DIR / "config.json"
HISTORY_FILE = CONFIG_DIR / "history.json"
SAVED_CHANNELS_FILE = CONFIG_DIR / "saved_channels.json"
SAVED_VIDEOS_FILE = CONFIG_DIR / "saved_videos.json"
CUSTOM_PLAYLISTS_FILE = CONFIG_DIR / "custom_playlists.json"

# Default configuration
DEFAULT_CONFIG = {
    "player": "mpv",  # mpv or vlc
    "max_results": 20,
    "quality": "best",
    "download_path": str(Path.home() / "Downloads"),
    "preferred_browser": "chrome",  # for cookies
    "use_sponsorblock": True,
    "audio_only": False
}

class YtX:
    def __init__(self):
        self.config = self.load_config()
        self.history = self.load_history()
        self.saved_channels = self.load_saved_channels()
        self.saved_videos = self.load_saved_videos()
        self.custom_playlists = self.load_custom_playlists()
        
    def ensure_config_dir(self):
        """Create config directory if it doesn't exist"""
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    
    def load_config(self) -> dict:
        """Load configuration from file"""
        self.ensure_config_dir()
        if CONFIG_FILE.exists():
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                return {**DEFAULT_CONFIG, **json.load(f)}
        return DEFAULT_CONFIG.copy()
    
    def save_config(self):
        """Save configuration to file"""
        self.ensure_config_dir()
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2)
    
    def load_history(self) -> list:
        """Load watch history"""
        if HISTORY_FILE.exists():
            with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def save_history(self):
        """Save watch history"""
        self.ensure_config_dir()
        with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.history[-100:], f, indent=2)  # Keep last 100
    
    def load_saved_channels(self) -> list:
        """Load saved channels"""
        if SAVED_CHANNELS_FILE.exists():
            with open(SAVED_CHANNELS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def save_saved_channels(self):
        """Save channels list"""
        self.ensure_config_dir()
        with open(SAVED_CHANNELS_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.saved_channels, f, indent=2)
    
    def load_saved_videos(self) -> list:
        """Load saved videos"""
        if SAVED_VIDEOS_FILE.exists():
            with open(SAVED_VIDEOS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def save_saved_videos(self):
        """Save videos list"""
        self.ensure_config_dir()
        with open(SAVED_VIDEOS_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.saved_videos, f, indent=2)
    
    def load_custom_playlists(self) -> list:
        """Load custom playlists"""
        if CUSTOM_PLAYLISTS_FILE.exists():
            with open(CUSTOM_PLAYLISTS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def save_custom_playlists(self):
        """Save custom playlists"""
        self.ensure_config_dir()
        with open(CUSTOM_PLAYLISTS_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.custom_playlists, f, indent=2)
    
    def check_dependencies(self) -> Dict[str, bool]:
        """Check if required dependencies are installed"""
        deps = {
            'yt-dlp': self._check_command('yt-dlp'),
            'mpv': self._check_command('mpv'),
            'vlc': self._check_command('vlc')
        }
        return deps
    
    def _check_command(self, command: str) -> bool:
        """Check if a command exists"""
        try:
            if sys.platform == "win32":
                subprocess.run(["where", command], capture_output=True, check=True)
            else:
                subprocess.run(["which", command], capture_output=True, check=True)
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            return False
    
    def search_videos(self, query: str) -> List[Dict]:
        """Search for videos using yt-dlp"""
        try:
            cmd = [
                'yt-dlp',
                '--dump-json',
                '--flat-playlist',
                f'ytsearch{self.config["max_results"]}:{query}'
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
            
            if result.returncode != 0:
                print(f"Error: {result.stderr}")
                return []
            
            videos = []
            for line in result.stdout.strip().split('\n'):
                if line:
                    try:
                        video = json.loads(line)
                        videos.append({
                            'id': video.get('id', ''),
                            'title': video.get('title', 'Unknown'),
                            'url': f"https://www.youtube.com/watch?v={video.get('id', '')}",
                            'duration': video.get('duration_string', 'N/A'),
                            'uploader': video.get('uploader', 'Unknown'),
                            'view_count': video.get('view_count', 0)
                        })
                    except json.JSONDecodeError:
                        continue
            
            return videos
        except Exception as e:
            print(f"Search error: {e}")
            return []
    
    def get_trending(self) -> List[Dict]:
        """Get trending videos"""
        return self.search_videos("trending")
    
    def play_video(self, url: str, audio_only: bool = False):
        """Play video using configured player"""
        player = self.config['player']
        
        if not self._check_command(player):
            print(f"Error: {player} not found. Please install {player} or change player in config.")
            return
        
        print(f"\n🎬 Playing with {player}...\n")
        
        try:
            if player == 'mpv':
                cmd = ['mpv']
                if audio_only or self.config.get('audio_only', False):
                    cmd.extend(['--no-video'])
                cmd.append(url)
            elif player == 'vlc':
                cmd = ['vlc', url]
            else:
                print(f"Unsupported player: {player}")
                return
            
            # Add to history
            self.history.append({'url': url, 'timestamp': str(subprocess.run(['date'], capture_output=True, text=True).stdout.strip())})
            self.save_history()
            
            subprocess.run(cmd)
        except Exception as e:
            print(f"Playback error: {e}")
    
    def download_video(self, url: str, audio_only: bool = False):
        """Download video using yt-dlp"""
        download_path = self.config['download_path']
        
        print(f"\n⬇️  Downloading to {download_path}...\n")
        
        try:
            cmd = [
                'yt-dlp',
                '-o', f"{download_path}/%(title)s.%(ext)s"
            ]
            
            if audio_only:
                cmd.extend(['-x', '--audio-format', 'mp3'])
            else:
                cmd.extend(['-f', self.config['quality']])
            
            if self.config.get('use_sponsorblock', False):
                cmd.extend(['--sponsorblock-mark', 'all'])
            
            cmd.append(url)
            
            subprocess.run(cmd)
            print("\n✅ Download complete!\n")
        except Exception as e:
            print(f"Download error: {e}")
    
    def add_saved_channel(self, channel_url: str, channel_name: str):
        """Add channel to saved list"""
        channel = {'name': channel_name, 'url': channel_url}
        if channel not in self.saved_channels:
            self.saved_channels.append(channel)
            self.save_saved_channels()
            print(f"✅ Added {channel_name} to saved channels")
        else:
            print(f"ℹ️  {channel_name} already in saved channels")
    
    def add_saved_video(self, video_url: str, video_title: str):
        """Add video to saved list"""
        video = {'title': video_title, 'url': video_url}
        if video not in self.saved_videos:
            self.saved_videos.append(video)
            self.save_saved_videos()
            print(f"✅ Added {video_title} to saved videos")
        else:
            print(f"ℹ️  {video_title} already in saved videos")

def clear_screen():
    """Clear terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    """Print application banner"""
    banner = """
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║              🎥  YT-X Terminal Browser  🎥              ║
║                                                           ║
║          Windows & Mac YouTube Terminal Browser          ║
║                  Inspired by Benexl/yt-x                 ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """
    print(banner)

def display_menu():
    """Display main menu"""
    print("\n" + "─" * 60)
    print("Main Menu:")
    print("  [1]  🔍 Search Videos")
    print("  [2]  🔥 Trending Videos")
    print("  [3]  📺 Saved Channels")
    print("  [4]  💾 Saved Videos")
    print("  [5]  📋 Custom Playlists")
    print("  [6]  🕒 Watch History")
    print("  [7]  ⚙️  Settings")
    print("  [8]  📥 Download Video")
    print("  [9]  ℹ️  Check Dependencies")
    print("  [0]  ❌ Exit")
    print("─" * 60)

def main():
    parser = argparse.ArgumentParser(description='YT-X: Cross-platform YouTube Terminal Browser')
    parser.add_argument('-e', '--edit-config', action='store_true', help='Edit configuration file')
    parser.add_argument('-p', '--player', choices=['mpv', 'vlc'], help='Set video player')
    parser.add_argument('--update', action='store_true', help='Update yt-x')
    parser.add_argument('-v', '--version', action='store_true', help='Show version')
    
    args = parser.parse_args()
    
    if args.version:
        print("YT-X v1.0.0 (Cross-platform edition)")
        return
    
    if args.update:
        print("Updating yt-x...")
        print("Run: git pull origin main")
        return
    
    ytx = YtX()
    
    if args.player:
        ytx.config['player'] = args.player
        ytx.save_config()
        print(f"Player set to {args.player}")
        return
    
    if args.edit_config:
        config_editor = os.environ.get('EDITOR', 'notepad' if sys.platform == 'win32' else 'nano')
        subprocess.run([config_editor, str(CONFIG_FILE)])
        return
    
    clear_screen()
    print_banner()
    
    while True:
        display_menu()
        choice = input("\nEnter your choice: ").strip()
        
        if choice == '1':
            query = input("\n🔍 Enter search query: ").strip()
            if query:
                print("\n⏳ Searching...")
                videos = ytx.search_videos(query)
                
                if videos:
                    print(f"\n📺 Found {len(videos)} videos:\n")
                    for idx, video in enumerate(videos, 1):
                        print(f"[{idx}] {video['title']}")
                        print(f"    👤 {video['uploader']} | ⏱️  {video['duration']} | 👁️  {video.get('view_count', 0):,} views")
                        print()
                    
                    action = input("Enter video number to play (or 's' to save, 'd' to download): ").strip()
                    
                    if action.isdigit():
                        idx = int(action) - 1
                        if 0 <= idx < len(videos):
                            ytx.play_video(videos[idx]['url'])
                    elif action.startswith('s'):
                        num = input("Enter video number to save: ").strip()
                        if num.isdigit():
                            idx = int(num) - 1
                            if 0 <= idx < len(videos):
                                ytx.add_saved_video(videos[idx]['url'], videos[idx]['title'])
                    elif action.startswith('d'):
                        num = input("Enter video number to download: ").strip()
                        if num.isdigit():
                            idx = int(num) - 1
                            if 0 <= idx < len(videos):
                                audio = input("Audio only? (y/n): ").strip().lower() == 'y'
                                ytx.download_video(videos[idx]['url'], audio)
        
        elif choice == '2':
            print("\n⏳ Loading trending videos...")
            videos = ytx.get_trending()
            
            if videos:
                print(f"\n🔥 Trending videos:\n")
                for idx, video in enumerate(videos, 1):
                    print(f"[{idx}] {video['title']}")
                    print(f"    👤 {video['uploader']} | ⏱️  {video['duration']}")
                    print()
                
                action = input("Enter video number to play: ").strip()
                if action.isdigit():
                    idx = int(action) - 1
                    if 0 <= idx < len(videos):
                        ytx.play_video(videos[idx]['url'])
        
        elif choice == '3':
            if ytx.saved_channels:
                print("\n📺 Saved Channels:\n")
                for idx, channel in enumerate(ytx.saved_channels, 1):
                    print(f"[{idx}] {channel['name']}")
                    print(f"    🔗 {channel['url']}")
                    print()
            else:
                print("\nℹ️  No saved channels yet.")
        
        elif choice == '4':
            if ytx.saved_videos:
                print("\n💾 Saved Videos:\n")
                for idx, video in enumerate(ytx.saved_videos, 1):
                    print(f"[{idx}] {video['title']}")
                    print(f"    🔗 {video['url']}")
                    print()
                
                action = input("Enter video number to play: ").strip()
                if action.isdigit():
                    idx = int(action) - 1
                    if 0 <= idx < len(ytx.saved_videos):
                        ytx.play_video(ytx.saved_videos[idx]['url'])
            else:
                print("\nℹ️  No saved videos yet.")
        
        elif choice == '5':
            print("\n📋 Custom Playlists feature coming soon!")
        
        elif choice == '6':
            if ytx.history:
                print("\n🕒 Watch History (last 10):\n")
                for idx, item in enumerate(ytx.history[-10:], 1):
                    print(f"[{idx}] {item['url']}")
                    print()
            else:
                print("\nℹ️  No watch history yet.")
        
        elif choice == '7':
            print("\n⚙️  Settings:")
            print(f"  Current Player: {ytx.config['player']}")
            print(f"  Max Results: {ytx.config['max_results']}")
            print(f"  Download Path: {ytx.config['download_path']}")
            print(f"  Quality: {ytx.config['quality']}")
            print(f"  SponsorBlock: {ytx.config.get('use_sponsorblock', False)}")
            print("\nRun 'yt-x -e' to edit configuration file")
        
        elif choice == '8':
            url = input("\nEnter video URL: ").strip()
            if url:
                audio = input("Audio only? (y/n): ").strip().lower() == 'y'
                ytx.download_video(url, audio)
        
        elif choice == '9':
            deps = ytx.check_dependencies()
            print("\n📦 Dependencies Status:\n")
            for dep, installed in deps.items():
                status = "✅ Installed" if installed else "❌ Not found"
                print(f"  {dep}: {status}")
        
        elif choice == '0':
            print("\n👋 Thanks for using YT-X! Goodbye!\n")
            break
        
        else:
            print("\n❌ Invalid choice. Please try again.")
        
        input("\nPress Enter to continue...")
        clear_screen()
        print_banner()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted. Goodbye!\n")
        sys.exit(0)
