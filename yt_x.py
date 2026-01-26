#!/usr/bin/env python3
"""
YT-X: YouTube Terminal Browser for Windows
Browse and play YouTube videos from your terminal
"""

import os
import sys
import webbrowser
from typing import List, Dict

try:
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
except ImportError:
    print("Error: google-api-python-client not installed.")
    print("Install with: pip install google-api-python-client")
    sys.exit(1)

# Configuration
API_KEY = "YOUR_YOUTUBE_API_KEY_HERE"  # Replace with your API key
MAX_RESULTS = 10

class YouTubeTerminal:
    def __init__(self, api_key: str):
        """Initialize YouTube API client"""
        if api_key == "YOUR_YOUTUBE_API_KEY_HERE":
            print("\n⚠️  Warning: Using demo mode without API key")
            print("To use full features, get a free API key from:")
            print("https://console.cloud.google.com/apis/credentials\n")
            self.youtube = None
        else:
            try:
                self.youtube = build('youtube', 'v3', developerKey=api_key)
            except Exception as e:
                print(f"Error initializing YouTube API: {e}")
                self.youtube = None

    def search_videos(self, query: str, max_results: int = MAX_RESULTS) -> List[Dict]:
        """Search for YouTube videos"""
        if not self.youtube:
            return self._demo_results(query)
        
        try:
            request = self.youtube.search().list(
                part="snippet",
                q=query,
                type="video",
                maxResults=max_results,
                order="relevance"
            )
            response = request.execute()
            
            videos = []
            for item in response.get('items', []):
                video = {
                    'id': item['id']['videoId'],
                    'title': item['snippet']['title'],
                    'channel': item['snippet']['channelTitle'],
                    'description': item['snippet']['description'][:100] + '...',
                    'url': f"https://www.youtube.com/watch?v={item['id']['videoId']}"
                }
                videos.append(video)
            
            return videos
        
        except HttpError as e:
            print(f"An HTTP error occurred: {e}")
            return []
        except Exception as e:
            print(f"An error occurred: {e}")
            return []

    def _demo_results(self, query: str) -> List[Dict]:
        """Return demo results when API key is not available"""
        return [{
            'id': 'demo',
            'title': f'Demo result for: {query}',
            'channel': 'Demo Channel',
            'description': 'Add your YouTube API key to see real results',
            'url': f'https://www.youtube.com/results?search_query={query.replace(" ", "+")}'
        }]

    def display_results(self, videos: List[Dict]):
        """Display search results in terminal"""
        if not videos:
            print("\n❌ No results found.\n")
            return
        
        print("\n" + "="*70)
        print("🔍 SEARCH RESULTS")
        print("="*70 + "\n")
        
        for idx, video in enumerate(videos, 1):
            print(f"[{idx}] 📺 {video['title']}")
            print(f"    👤 {video['channel']}")
            print(f"    📝 {video['description']}")
            print(f"    🔗 {video['url']}")
            print()

    def play_video(self, url: str):
        """Open video in default browser"""
        print(f"\n🎬 Opening video in browser...\n")
        webbrowser.open(url)

def clear_screen():
    """Clear terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    """Print application banner"""
    banner = """
    ╔═══════════════════════════════════════════╗
    ║                                           ║
    ║           🎥  YT-X Terminal  🎥          ║
    ║                                           ║
    ║      YouTube Browser for Windows          ║
    ║                                           ║
    ╚═══════════════════════════════════════════╝
    """
    print(banner)

def main():
    """Main application loop"""
    clear_screen()
    print_banner()
    
    # Initialize YouTube client
    yt = YouTubeTerminal(API_KEY)
    
    current_results = []
    
    while True:
        print("\n" + "-"*70)
        print("Options:")
        print("  [1] 🔍 Search videos")
        print("  [2] ▶️  Play video (enter number from results)")
        print("  [3] 🔄 Clear screen")
        print("  [4] ❌ Exit")
        print("-"*70)
        
        choice = input("\nEnter your choice: ").strip()
        
        if choice == '1':
            query = input("\n🔍 Enter search query: ").strip()
            if query:
                print("\n⏳ Searching...")
                current_results = yt.search_videos(query)
                yt.display_results(current_results)
            else:
                print("\n⚠️  Please enter a search query.")
        
        elif choice == '2':
            if not current_results:
                print("\n⚠️  No search results available. Search first!")
                continue
            
            try:
                video_num = input("\nEnter video number to play: ").strip()
                video_idx = int(video_num) - 1
                
                if 0 <= video_idx < len(current_results):
                    yt.play_video(current_results[video_idx]['url'])
                else:
                    print("\n❌ Invalid video number.")
            except ValueError:
                print("\n❌ Please enter a valid number.")
        
        elif choice == '3':
            clear_screen()
            print_banner()
        
        elif choice == '4':
            print("\n👋 Thanks for using YT-X! Goodbye!\n")
            sys.exit(0)
        
        else:
            print("\n❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted. Goodbye!\n")
        sys.exit(0)
