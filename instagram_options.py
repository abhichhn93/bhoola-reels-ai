#!/usr/bin/env python3
"""
Instagram Data Collection Options
Shows different ways to get your Instagram data for BhoolaReelsAI
"""

import os
import json
from pathlib import Path

def show_instagram_options():
    """Show all available Instagram data collection methods"""
    
    print("📸 INSTAGRAM DATA COLLECTION OPTIONS")
    print("=" * 50)
    
    print("\n🎯 WHAT WE WANT TO ANALYZE:")
    print("- Your Instagram posts and reels")
    print("- Comments and engagement")
    print("- Which content performs best")
    print("- Humor patterns in your posts")
    print("- Audience response data")
    
    print("\n📋 OPTION 1: INSTAGRAM EXPORT (RECOMMENDED)")
    print("-" * 40)
    print("✅ Pros:")
    print("  - 100% legal and official")
    print("  - Complete data including deleted posts")
    print("  - Comments, likes, story views")
    print("  - Direct messages (if needed)")
    print("  - No API limits or tokens needed")
    
    print("❌ Cons:")
    print("  - Manual process (once per analysis)")
    print("  - Not real-time")
    
    print("🔧 How to get it:")
    print("  1. Instagram > Settings > Privacy > Download Your Information")
    print("  2. Select: Posts, Comments, Stories, Messages")
    print("  3. Format: JSON")
    print("  4. Download when ready (takes 1-2 days)")
    
    print("\n📋 OPTION 2: INSTAGRAM BASIC DISPLAY API")
    print("-" * 40)
    print("✅ Pros:")
    print("  - Official API")
    print("  - Real-time data")
    print("  - Access to media and basic info")
    
    print("❌ Cons:")
    print("  - Limited data (no comments, engagement)")
    print("  - Complex setup")
    print("  - Facebook Developer approval needed")
    
    print("🔧 Setup required:")
    print("  - Facebook Developer Account")
    print("  - Instagram Basic Display App")
    print("  - Access Token generation")
    
    print("\n📋 OPTION 3: WEB SCRAPING")
    print("-" * 40)
    print("✅ Pros:")
    print("  - Complete data access")
    print("  - Real-time")
    print("  - All engagement metrics")
    
    print("❌ Cons:")
    print("  - Against Instagram ToS")
    print("  - Can break if Instagram changes")
    print("  - Risk of account restrictions")
    
    print("🔧 Implementation:")
    print("  - Selenium browser automation")
    print("  - Login with your credentials")
    print("  - Parse HTML data")

def create_instagram_export_analyzer():
    """Create script to analyze Instagram export data"""
    
    analyzer_content = '''#!/usr/bin/env python3
"""
Instagram Export Data Analyzer
Analyzes Instagram data export for humor and engagement patterns
"""

import json
import os
from datetime import datetime
from pathlib import Path
import sys

# Add humor analysis
sys.path.append(str(Path(__file__).parent))
try:
    from humor_mind import BhoolaHumorMind
except ImportError:
    print("❌ humor_mind.py not found")
    sys.exit(1)

class InstagramExportAnalyzer:
    """Analyzes Instagram export data"""
    
    def __init__(self, export_folder):
        self.export_folder = Path(export_folder)
        self.humor_analyzer = BhoolaHumorMind()
        
        # Look for Instagram export files
        self.posts_file = self.export_folder / "content" / "posts_1.json"
        self.comments_file = self.export_folder / "comments" / "post_comments.json"
        self.stories_file = self.export_folder / "content" / "stories.json"
    
    def analyze_posts(self):
        """Analyze Instagram posts for humor patterns"""
        
        if not self.posts_file.exists():
            print(f"❌ Posts file not found: {self.posts_file}")
            return
        
        with open(self.posts_file, 'r') as f:
            posts_data = json.load(f)
        
        print(f"📊 Found {len(posts_data)} posts")
        
        humor_scores = []
        best_posts = []
        
        for post in posts_data:
            media = post.get('media', [{}])[0]
            caption = media.get('title', '')
            
            if caption:
                # Analyze humor
                humor_analysis = self.humor_analyzer.analyze_humor(caption)
                humor_scores.append(humor_analysis['overall_score'])
                
                if humor_analysis['overall_score'] >= 3.5:
                    best_posts.append({
                        'caption': caption[:100] + '...',
                        'score': humor_analysis['overall_score'],
                        'date': post.get('creation_timestamp', 0)
                    })
        
        # Results
        avg_humor = sum(humor_scores) / len(humor_scores) if humor_scores else 0
        print(f"🎭 Average humor score: {avg_humor:.2f}/5")
        
        print(f"\\n🏆 TOP PERFORMING POSTS:")
        for post in sorted(best_posts, key=lambda x: x['score'], reverse=True)[:5]:
            print(f"  {post['score']:.1f}⭐ {post['caption']}")
    
    def analyze_engagement(self):
        """Analyze comment engagement patterns"""
        
        if not self.comments_file.exists():
            print(f"❌ Comments file not found: {self.comments_file}")
            return
        
        with open(self.comments_file, 'r') as f:
            comments_data = json.load(f)
        
        print(f"\\n💬 Found comments on {len(comments_data)} posts")
        
        total_comments = 0
        for post_comments in comments_data:
            total_comments += len(post_comments.get('string_list_data', []))
        
        print(f"💬 Total comments received: {total_comments}")
    
    def generate_report(self):
        """Generate comprehensive humor analysis report"""
        
        print("\\n📋 INSTAGRAM HUMOR ANALYSIS REPORT")
        print("=" * 50)
        
        self.analyze_posts()
        self.analyze_engagement()
        
        print("\\n🎯 RECOMMENDATIONS:")
        print("- Focus on content scoring 3.5+ stars")
        print("- Analyze patterns in high-performing posts")
        print("- Test similar humor styles in new content")

def main():
    """Main function"""
    
    print("📸 Instagram Export Analyzer")
    print("=" * 40)
    
    export_folder = input("Enter path to Instagram export folder: ").strip()
    
    if not export_folder:
        print("❌ No folder specified")
        return
    
    if not Path(export_folder).exists():
        print(f"❌ Folder not found: {export_folder}")
        return
    
    analyzer = InstagramExportAnalyzer(export_folder)
    analyzer.generate_report()

if __name__ == "__main__":
    main()
'''
    
    analyzer_file = Path("/Users/abhichauhan/Desktop/Core_Project/BhoolaReelsAI/instagram_analyzer.py")
    with open(analyzer_file, 'w') as f:
        f.write(analyzer_content)
    
    print(f"✅ Created Instagram export analyzer: {analyzer_file}")

def create_simple_scraper():
    """Create basic Instagram scraper for your own account"""
    
    scraper_content = '''#!/usr/bin/env python3
"""
Simple Instagram Scraper
ONLY for your own account analysis - use responsibly
"""

import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from pathlib import Path

class SimpleInstagramScraper:
    """Basic Instagram scraper for personal account analysis"""
    
    def __init__(self):
        # Setup Chrome options
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        # chrome_options.add_argument("--headless")  # Uncomment for headless mode
        
        self.driver = webdriver.Chrome(options=chrome_options)
        self.posts_data = []
    
    def login(self, username, password):
        """Login to Instagram"""
        
        print("🔐 Logging into Instagram...")
        self.driver.get("https://www.instagram.com/accounts/login/")
        time.sleep(3)
        
        # Enter credentials
        username_input = self.driver.find_element(By.NAME, "username")
        password_input = self.driver.find_element(By.NAME, "password")
        
        username_input.send_keys(username)
        password_input.send_keys(password)
        
        # Click login
        login_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        login_button.click()
        
        time.sleep(5)
        print("✅ Logged in")
    
    def scrape_own_posts(self, username, limit=20):
        """Scrape your own posts"""
        
        print(f"📸 Scraping posts from @{username}...")
        self.driver.get(f"https://www.instagram.com/{username}/")
        time.sleep(3)
        
        posts = self.driver.find_elements(By.XPATH, "//article//a[@href]")[:limit]
        
        for i, post in enumerate(posts):
            try:
                post_url = post.get_attribute('href')
                print(f"📝 Analyzing post {i+1}/{len(posts)}")
                
                # Get post details
                self.driver.get(post_url)
                time.sleep(2)
                
                # Extract caption
                try:
                    caption_element = self.driver.find_element(By.XPATH, "//article//span[contains(@class, 'span')]")
                    caption = caption_element.text
                except:
                    caption = ""
                
                # Extract likes (if visible)
                try:
                    likes_element = self.driver.find_element(By.XPATH, "//section//button[contains(text(), 'like')]")
                    likes = likes_element.text
                except:
                    likes = "Hidden"
                
                self.posts_data.append({
                    'url': post_url,
                    'caption': caption,
                    'likes': likes,
                    'scraped_at': time.time()
                })
                
            except Exception as e:
                print(f"❌ Error scraping post {i+1}: {e}")
                continue
        
        print(f"✅ Scraped {len(self.posts_data)} posts")
    
    def save_data(self, filename="instagram_scraped_data.json"):
        """Save scraped data"""
        
        with open(filename, 'w') as f:
            json.dump(self.posts_data, f, indent=2)
        
        print(f"💾 Saved data to {filename}")
    
    def close(self):
        """Close browser"""
        self.driver.quit()

def main():
    """Main scraper function"""
    
    print("🕷️  Instagram Personal Account Scraper")
    print("⚠️  WARNING: Use only on your own account!")
    print("=" * 50)
    
    username = input("Instagram username: ").strip()
    password = input("Instagram password: ").strip()
    
    if not username or not password:
        print("❌ Username and password required")
        return
    
    scraper = SimpleInstagramScraper()
    
    try:
        scraper.login(username, password)
        scraper.scrape_own_posts(username, limit=20)
        scraper.save_data()
        
        print("\\n✅ Scraping complete!")
        print("📊 Use instagram_analyzer.py to analyze the data")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    
    finally:
        scraper.close()

if __name__ == "__main__":
    main()
'''
    
    scraper_file = Path("/Users/abhichauhan/Desktop/Core_Project/BhoolaReelsAI/instagram_scraper.py")
    with open(scraper_file, 'w') as f:
        f.write(scraper_content)
    
    print(f"✅ Created Instagram scraper: {scraper_file}")

def main():
    """Main function to show options"""
    
    show_instagram_options()
    
    print("\n🤔 WHICH OPTION DO YOU WANT?")
    print("1. Instagram Export Analyzer (recommended)")
    print("2. Instagram Scraper (your own account)")
    print("3. Show me how to set up the official API")
    
    choice = input("\nChoose option (1-3): ").strip()
    
    if choice == "1":
        create_instagram_export_analyzer()
        print("\n✅ Created Instagram export analyzer!")
        print("📋 Next steps:")
        print("1. Go to Instagram > Settings > Privacy > Download Your Information")
        print("2. Select JSON format and all data types")
        print("3. Wait for download link (1-2 days)")
        print("4. Run: python instagram_analyzer.py")
        
    elif choice == "2":
        create_simple_scraper()
        print("\n✅ Created Instagram scraper!")
        print("⚠️  WARNING: Use responsibly, only on your own account")
        print("📋 Next steps:")
        print("1. Install: pip install selenium")
        print("2. Install Chrome WebDriver")
        print("3. Run: python instagram_scraper.py")
        
    elif choice == "3":
        print("\n📋 OFFICIAL API SETUP:")
        print("1. Go to https://developers.facebook.com/")
        print("2. Create new app")
        print("3. Add Instagram Basic Display product")
        print("4. Configure redirect URIs and permissions")
        print("5. Generate user access token")
        print("6. Add token to .env file")
        
    else:
        print("❌ Invalid choice")

if __name__ == "__main__":
    main()
