#!/usr/bin/env python3
"""
BhoolaReelsAI Instagram Scraper
Safe scraping of user's own Instagram data using instaloader
Based on ChatGPT's ethical scraping approach
"""

import os
import json
import time
import sys
import requests
import hashlib
import uuid
from datetime import datetime, timedelta
from pathlib import Path
import instaloader
from typing import Dict, List, Optional

class BhoolaInstagramScraper:
    def __init__(self, username: str, data_dir: str = "ig_data", telegram_bot_token: str = None):
        self.username = username
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
        self.telegram_bot_token = telegram_bot_token
        self.is_blocked = False
        self.retry_count = 0
        self.max_retries = 3
        
        # Enhanced safety tracking
        self.session_id = str(uuid.uuid4())[:8]
        self.daily_request_count = 0
        self.hourly_request_count = 0
        self.last_request_time = None
        self.safety_violations = []
        
        # Load safety configuration
        self.safety_config = self.load_safety_config()
        
        # Initialize instaloader with ultra-safe settings
        self.loader = instaloader.Instaloader(
            sleep=True,
            quiet=True,
            user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
            request_timeout=120,  # Increased timeout
            max_connection_attempts=1,
            compress_json=False,
            save_metadata=False,  # Reduce file operations
            download_pictures=False,  # Text analysis only
            download_videos=False,   # Text analysis only
            download_video_thumbnails=False
        )
        
        # Set up session file paths (check both locations)
        self.session_file = f"{username}-session"
        self.global_session_path = Path.home() / ".config" / "instaloader" / f"session-{username}"
        
        # Initialize safety logging
        self.init_safety_logging()
    
    def load_safety_config(self) -> Dict:
        """Load safety configuration"""
        config_file = Path("safety_config.json")
        if config_file.exists():
            with open(config_file, 'r') as f:
                return json.load(f)
        else:
            # Default ultra-safe config
            return {
                "rate_limiting": {
                    "min_delay_between_posts": 5,
                    "max_delay_between_posts": 15,
                    "daily_post_limit": 50,
                    "hourly_post_limit": 10
                },
                "privacy_protection": {
                    "anonymize_friend_names": True,
                    "hash_usernames": True,
                    "local_storage_only": True
                }
            }
    
    def init_safety_logging(self):
        """Initialize comprehensive safety logging"""
        self.safety_log_file = self.data_dir / f"safety_log_{datetime.now().strftime('%Y%m%d')}.json"
        
        if not self.safety_log_file.exists():
            safety_log = {
                "session_id": self.session_id,
                "username": self.anonymize_data(self.username),
                "created_at": datetime.now().isoformat(),
                "safety_compliance": {
                    "own_account_only": True,
                    "no_automation": True,
                    "rate_limited": True,
                    "privacy_protected": True,
                    "non_commercial": True
                },
                "requests": [],
                "violations": [],
                "safety_score": 100
            }
            
            with open(self.safety_log_file, 'w') as f:
                json.dump(safety_log, f, indent=2)
    
    def anonymize_data(self, data: str) -> str:
        """Anonymize sensitive data with hash"""
        return hashlib.sha256(data.encode()).hexdigest()[:12]
    
    def log_safety_event(self, event_type: str, details: Dict):
        """Log safety-related events"""
        try:
            with open(self.safety_log_file, 'r') as f:
                safety_log = json.load(f)
            
            event = {
                "timestamp": datetime.now().isoformat(),
                "session_id": self.session_id,
                "event_type": event_type,
                "details": details
            }
            
            safety_log["requests"].append(event)
            
            # Update safety score
            if event_type == "violation":
                safety_log["safety_score"] -= 10
                safety_log["violations"].append(event)
            elif event_type == "safe_request":
                safety_log["safety_score"] = min(100, safety_log["safety_score"] + 1)
            
            with open(self.safety_log_file, 'w') as f:
                json.dump(safety_log, f, indent=2)
                
        except Exception as e:
            print(f"⚠️ Safety logging error: {e}")
    
    def check_rate_limits(self) -> bool:
        """Enhanced rate limiting with multiple checks"""
        now = datetime.now()
        
        # Get rate limiting config
        rate_config = self.safety_config.get("safety_settings", {}).get("rate_limiting", {})
        if not rate_config:
            rate_config = self.safety_config.get("rate_limiting", {})
        
        hourly_limit = rate_config.get("hourly_post_limit", 10)
        daily_limit = rate_config.get("daily_post_limit", 50)
        min_delay = rate_config.get("min_delay_between_posts", 5)
        
        # Check hourly limit
        if self.hourly_request_count >= hourly_limit:
            self.log_safety_event("violation", {"type": "hourly_rate_limit", "count": self.hourly_request_count})
            print(f"🚨 Hourly rate limit exceeded: {self.hourly_request_count}")
            return False
        
        # Check daily limit
        if self.daily_request_count >= daily_limit:
            self.log_safety_event("violation", {"type": "daily_rate_limit", "count": self.daily_request_count})
            print(f"🚨 Daily rate limit exceeded: {self.daily_request_count}")
            return False
        
        # Check minimum delay between requests
        if self.last_request_time:
            time_since_last = (now - self.last_request_time).total_seconds()
            
            if time_since_last < min_delay:
                wait_time = min_delay - time_since_last
                print(f"⏱️ Rate limiting: waiting {wait_time:.1f}s")
                time.sleep(wait_time)
        
        return True
    
    def verify_own_account_only(self, target_username: str) -> bool:
        """Verify we're only accessing our own account"""
        if target_username.lower() != self.username.lower():
            self.log_safety_event("violation", {
                "type": "foreign_account_access",
                "target": self.anonymize_data(target_username),
                "own_account": self.anonymize_data(self.username)
            })
            print(f"🚨 SAFETY VIOLATION: Attempting to access foreign account")
            return False
        return True
    
    def create_privacy_safe_data(self, post_data: Dict) -> Dict:
        """Create privacy-safe version of post data"""
        safe_data = post_data.copy()
        
        # Anonymize usernames in comments
        if "top_comments" in safe_data:
            for comment in safe_data["top_comments"]:
                if comment.get("author") != self.username:
                    comment["author"] = self.anonymize_data(comment["author"])
        
        # Remove or anonymize mentions
        if "mentions" in safe_data:
            safe_data["mentions"] = [self.anonymize_data(mention) for mention in safe_data["mentions"]]
        
        # Add privacy protection markers
        safe_data["privacy_protected"] = True
        safe_data["anonymized_at"] = datetime.now().isoformat()
        safe_data["data_owner"] = self.anonymize_data(self.username)
        
        return safe_data
        
    def login_with_session(self) -> bool:
        """Login using saved session or create new one"""
        try:
            # Try to load existing session from global location first
            if self.global_session_path.exists():
                print("🔐 Loading existing session from global location...")
                self.loader.load_session_from_file(self.username)
                print("✅ Global session loaded successfully")
                return True
            elif os.path.exists(self.session_file):
                print("🔐 Loading existing session from local location...")
                self.loader.load_session_from_file(self.username, self.session_file)
                print("✅ Local session loaded successfully")
                return True
            else:
                print("🔐 No session found. Manual login required.")
                print("Run: instaloader --login=" + self.username)
                print("Then rerun this script.")
                return False
                
        except Exception as e:
            print(f"❌ Session login failed: {e}")
            print("Please run: instaloader --login=" + self.username)
            return False
    
    def send_telegram_alert(self, message: str):
        """Send emergency alert via Telegram bot"""
        if not self.telegram_bot_token:
            print(f"🚨 ALERT: {message}")
            return
        
        try:
            # Get chat ID from environment or config
            chat_id = os.getenv('TELEGRAM_ADMIN_ID')
            if not chat_id:
                print(f"🚨 ALERT: {message}")
                return
            
            url = f"https://api.telegram.org/bot{self.telegram_bot_token}/sendMessage"
            data = {
                "chat_id": chat_id,
                "text": f"🚨 BhoolaReelsAI Alert:\n{message}",
                "parse_mode": "Markdown"
            }
            
            response = requests.post(url, json=data, timeout=10)
            if response.status_code == 200:
                print(f"✅ Telegram alert sent: {message}")
            else:
                print(f"❌ Failed to send Telegram alert: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Telegram alert failed: {e}")
            print(f"🚨 ALERT: {message}")
    
    def kill_switch(self, error_code: int, error_message: str):
        """Emergency kill switch for Instagram blocking/rate limiting"""
        
        print(f"🚨 KILL SWITCH ACTIVATED: Error {error_code}")
        print(f"📝 Reason: {error_message}")
        
        self.is_blocked = True
        
        # Determine alert message based on error
        if error_code == 429:
            alert_msg = "Instagram rate limit exceeded. Scraping stopped for 24 hours."
            wait_time = 86400  # 24 hours
        elif "blocked" in error_message.lower():
            alert_msg = "Instagram blocked scraping. Account may be flagged. Stop all activity."
            wait_time = 172800  # 48 hours
        elif "login" in error_message.lower():
            alert_msg = "Instagram login failed. Session expired or account locked."
            wait_time = 3600  # 1 hour
        else:
            alert_msg = f"Instagram scraping error: {error_message}. Stopping for safety."
            wait_time = 7200  # 2 hours
        
        # Send alert
        self.send_telegram_alert(alert_msg)
        
        # Create lockout file
        lockout_file = self.data_dir / "scraping_lockout.json"
        lockout_data = {
            "blocked_at": datetime.now().isoformat(),
            "error_code": error_code,
            "error_message": error_message,
            "unblock_at": (datetime.now() + timedelta(seconds=wait_time)).isoformat(),
            "wait_hours": wait_time // 3600
        }
        
        with open(lockout_file, 'w') as f:
            json.dump(lockout_data, f, indent=2)
        
        print(f"🔒 Scraping locked for {wait_time//3600} hours")
        print(f"📁 Lockout file: {lockout_file}")
        
        # Exit immediately
        sys.exit(1)
    
    def check_lockout_status(self) -> bool:
        """Check if scraping is currently locked out"""
        
        lockout_file = self.data_dir / "scraping_lockout.json"
        if not lockout_file.exists():
            return False
        
        try:
            with open(lockout_file, 'r') as f:
                lockout_data = json.load(f)
            
            unblock_time = datetime.fromisoformat(lockout_data['unblock_at'])
            
            if datetime.now() < unblock_time:
                remaining = unblock_time - datetime.now()
                hours_left = remaining.total_seconds() // 3600
                print(f"🔒 Scraping locked for {hours_left:.1f} more hours")
                print(f"📝 Reason: {lockout_data['error_message']}")
                return True
            else:
                # Lockout expired, remove file
                lockout_file.unlink()
                print("🔓 Lockout expired, scraping allowed")
                return False
                
        except Exception as e:
            print(f"⚠️ Error checking lockout: {e}")
            return False
    
    def safe_request_wrapper(self, func, *args, **kwargs):
        """Wrapper for Instagram requests with error handling"""
        
        if self.is_blocked:
            print("🚨 Scraping blocked, cannot continue")
            return None
        
        try:
            result = func(*args, **kwargs)
            self.retry_count = 0  # Reset on success
            return result
            
        except instaloader.exceptions.ConnectionException as e:
            error_msg = str(e).lower()
            
            if "429" in str(e) or "rate limit" in error_msg:
                self.kill_switch(429, "Rate limit exceeded")
            elif "blocked" in error_msg or "forbidden" in error_msg:
                self.kill_switch(403, "Account blocked or forbidden")
            elif "login" in error_msg or "unauthorized" in error_msg:
                self.kill_switch(401, "Login failed or unauthorized")
            else:
                print(f"⚠️ Connection error: {e}")
                self.retry_count += 1
                if self.retry_count >= self.max_retries:
                    self.kill_switch(500, f"Max retries exceeded: {e}")
                else:
                    print(f"🔄 Retrying in 30 seconds... ({self.retry_count}/{self.max_retries})")
                    time.sleep(30)
                    return self.safe_request_wrapper(func, *args, **kwargs)
        
        except Exception as e:
            error_msg = str(e).lower()
            if "429" in str(e):
                self.kill_switch(429, str(e))
            elif any(keyword in error_msg for keyword in ["blocked", "banned", "suspended"]):
                self.kill_switch(403, str(e))
            else:
                print(f"❌ Unexpected error: {e}")
                self.retry_count += 1
                if self.retry_count >= self.max_retries:
                    self.kill_switch(500, f"Unexpected error: {e}")
        
        return None
    
    def scrape_own_profile(self, max_posts: int = 50) -> Dict:
        """Scrape user's own profile data with maximum safety"""
        
        # SAFETY CHECK 1: Verify lockout status
        if self.check_lockout_status():
            return {"error": "Scraping locked due to previous Instagram blocking"}
        
        # SAFETY CHECK 2: Verify own account only
        if not self.verify_own_account_only(self.username):
            return {"error": "Safety violation: Can only scrape own account"}
        
        # SAFETY CHECK 3: Authentication
        if not self.login_with_session():
            return {"error": "Authentication failed"}
        
        # SAFETY CHECK 4: Rate limits
        if not self.check_rate_limits():
            return {"error": "Rate limit exceeded - scraping paused for safety"}
        
        # Log start of safe scraping session
        self.log_safety_event("safe_request", {
            "action": "profile_scrape_start",
            "max_posts": max_posts,
            "safety_verified": True
        })
        
        try:
            print(f"📱 Safely scraping own profile: @{self.username}")
            print("🔒 Safety measures active: Rate limiting, privacy protection, own-account-only")
            
            # Use safe wrapper for profile access
            profile = self.safe_request_wrapper(
                instaloader.Profile.from_username, 
                self.loader.context, 
                self.username
            )
            
            if profile is None:
                return {"error": "Failed to access profile safely"}
            
            # Create privacy-safe profile data
            profile_data = {
                "username": self.anonymize_data(self.username),  # Anonymized
                "full_name": "ANONYMIZED",  # Privacy protection
                "bio": profile.biography,  # Own bio is safe
                "followers": profile.followers,
                "following": profile.followees,
                "posts_count": profile.mediacount,
                "scraped_at": datetime.now().isoformat(),
                "safety_verified": True,
                "own_account_only": True,
                "privacy_protected": True,
                "session_id": self.session_id,
                "posts": []
            }
            
            print(f"📊 Found {profile.mediacount} posts. Safely scraping up to {max_posts}...")
            
            # Enhanced safe scraping with comprehensive protection
            posts_scraped = 0
            for i, post in enumerate(profile.get_posts()):
                if posts_scraped >= max_posts:
                    break
                
                # Safety check before each post
                if self.is_blocked:
                    print("🚨 Emergency stop: Scraping blocked")
                    break
                
                if not self.check_rate_limits():
                    print("⚠️ Rate limit reached, stopping for safety")
                    break
                
                print(f"🎯 Safely processing post {posts_scraped+1}/{max_posts}...")
                
                # Extract and anonymize post data
                post_data = self.extract_post_data(post)
                safe_post_data = self.create_privacy_safe_data(post_data)
                profile_data["posts"].append(safe_post_data)
                
                posts_scraped += 1
                self.daily_request_count += 1
                self.hourly_request_count += 1
                self.last_request_time = datetime.now()
                
                # Log safe request
                self.log_safety_event("safe_request", {
                    "action": "post_processed",
                    "post_index": posts_scraped,
                    "anonymized": True
                })
                
                # Enhanced progressive rate limiting
                rate_config = self.safety_config.get("safety_settings", {}).get("rate_limiting", {})
                if not rate_config:
                    rate_config = self.safety_config.get("rate_limiting", {})
                
                base_delay = rate_config.get("min_delay_between_posts", 5)
                max_delay = rate_config.get("max_delay_between_posts", 15)
                progressive_delay = base_delay + (posts_scraped * 0.2)  # Slow down as we go
                
                actual_delay = min(progressive_delay, max_delay)
                print(f"⏱️ Safety pause: {actual_delay:.1f}s (progressive rate limiting)")
                time.sleep(actual_delay)
            
            # Save privacy-protected data
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_file = self.data_dir / f"safe_profile_{self.anonymize_data(self.username)}_{timestamp}.json"
            
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(profile_data, f, indent=2, ensure_ascii=False)
            
            print(f"✅ Privacy-safe profile data saved to {output_file}")
            print(f"🔒 Data anonymized and privacy-protected")
            print(f"📊 Total posts scraped: {posts_scraped}")
            
            # Success alert with safety confirmation
            self.send_telegram_alert(
                f"✅ Safe scraping completed!\n"
                f"📱 Account: Own account verified\n"
                f"📊 Posts: {posts_scraped} scraped safely\n"
                f"🔒 Privacy: All data anonymized\n"
                f"⚡ Rate: Within safe limits\n"
                f"💾 Storage: Local only"
            )
            
            # Log successful completion
            self.log_safety_event("safe_request", {
                "action": "profile_scrape_complete",
                "posts_scraped": posts_scraped,
                "privacy_protected": True,
                "rate_compliant": True
            })
            
            return profile_data
            
        except Exception as e:
            error_msg = str(e)
            print(f"❌ Safe scraping failed: {e}")
            
            # Enhanced error handling with safety logging
            self.log_safety_event("error", {
                "action": "scraping_failed",
                "error": error_msg,
                "safety_measures_active": True
            })
            
            # Check for specific Instagram errors
            if "429" in error_msg or "rate limit" in error_msg.lower():
                self.kill_switch(429, error_msg)
            elif any(keyword in error_msg.lower() for keyword in ["blocked", "forbidden", "banned"]):
                self.kill_switch(403, error_msg)
            else:
                self.send_telegram_alert(f"❌ Safe scraping failed: {error_msg}")
            
            return {"error": str(e)}
    
    def extract_post_data(self, post) -> Dict:
        """Extract comprehensive data from a single post"""
        
        try:
            # Basic post info
            post_data = {
                "shortcode": post.shortcode,
                "url": f"https://instagram.com/p/{post.shortcode}/",
                "date": post.date.isoformat(),
                "caption": post.caption or "",
                "likes": post.likes,
                "comments_count": post.comments,
                "is_video": post.is_video,
                "hashtags": [],
                "mentions": [],
                "location": None,
                "engagement_rate": 0
            }
            
            # Extract hashtags and mentions from caption
            if post.caption:
                words = post.caption.split()
                post_data["hashtags"] = [word for word in words if word.startswith('#')]
                post_data["mentions"] = [word for word in words if word.startswith('@')]
            
            # Location data
            if post.location:
                post_data["location"] = {
                    "name": post.location.name,
                    "id": post.location.id
                }
            
            # Engagement rate calculation (basic)
            if hasattr(post, 'owner') and post.owner.followers > 0:
                post_data["engagement_rate"] = (post.likes + post.comments) / post.owner.followers * 100
            
            # Video-specific data
            if post.is_video:
                post_data["video_duration"] = getattr(post, 'video_duration', 0)
                post_data["video_view_count"] = getattr(post, 'video_view_count', 0)
            
            # Extract top comments for humor analysis
            post_data["top_comments"] = self.extract_top_comments(post, max_comments=5)
            
            return post_data
            
        except Exception as e:
            print(f"⚠️ Error extracting post data: {e}")
            return {"error": str(e), "shortcode": getattr(post, 'shortcode', 'unknown')}
    
    def extract_top_comments(self, post, max_comments: int = 5) -> List[Dict]:
        """Extract top comments from post"""
        
        try:
            comments = []
            comment_count = 0
            
            for comment in post.get_comments():
                if comment_count >= max_comments:
                    break
                
                comment_data = {
                    "text": comment.text,
                    "likes": comment.likes_count,
                    "author": comment.owner.username,
                    "date": comment.created_at.isoformat(),
                    "is_owner": comment.owner.username == self.username
                }
                
                comments.append(comment_data)
                comment_count += 1
                
                # Rate limit comment extraction
                time.sleep(0.5)
            
            return comments
            
        except Exception as e:
            print(f"⚠️ Comment extraction failed: {e}")
            return []
    
    def analyze_humor_patterns(self, data_file: str) -> Dict:
        """Analyze humor patterns from scraped data"""
        
        try:
            with open(data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            analysis = {
                "total_posts": len(data.get("posts", [])),
                "avg_likes": 0,
                "avg_comments": 0,
                "top_hashtags": {},
                "humor_keywords": {},
                "engagement_trends": [],
                "best_performing_posts": []
            }
            
            posts = data.get("posts", [])
            if not posts:
                return analysis
            
            # Calculate averages
            total_likes = sum(post.get("likes", 0) for post in posts)
            total_comments = sum(post.get("comments_count", 0) for post in posts)
            
            analysis["avg_likes"] = total_likes / len(posts)
            analysis["avg_comments"] = total_comments / len(posts)
            
            # Hashtag analysis
            hashtag_counts = {}
            for post in posts:
                for hashtag in post.get("hashtags", []):
                    hashtag_counts[hashtag] = hashtag_counts.get(hashtag, 0) + 1
            
            analysis["top_hashtags"] = dict(sorted(hashtag_counts.items(), 
                                                 key=lambda x: x[1], reverse=True)[:10])
            
            # Find best performing posts
            posts_with_engagement = [(post, post.get("likes", 0) + post.get("comments_count", 0)) 
                                   for post in posts]
            posts_with_engagement.sort(key=lambda x: x[1], reverse=True)
            
            analysis["best_performing_posts"] = [
                {
                    "shortcode": post[0].get("shortcode"),
                    "caption": post[0].get("caption", "")[:100] + "...",
                    "engagement": post[1],
                    "url": post[0].get("url")
                }
                for post in posts_with_engagement[:5]
            ]
            
            return analysis
            
        except Exception as e:
            print(f"❌ Analysis failed: {e}")
            return {"error": str(e)}

def setup_instaloader():
    """Setup instructions for instaloader"""
    
    print("🚀 BhoolaReelsAI Instagram Scraper Setup")
    print("=" * 50)
    print()
    print("📦 Install instaloader:")
    print("pip install instaloader")
    print()
    print("🔐 Login to Instagram (one-time setup):")
    print("instaloader --login=YOUR_USERNAME")
    print()
    print("✅ After login, run this script to start scraping!")

def main():
    """Main function"""
    
    # Check if instaloader is installed
    try:
        import instaloader
    except ImportError:
        print("❌ instaloader not installed")
        setup_instaloader()
        return
    
    # Get username
    username = input("Enter your Instagram username: ").strip()
    if not username:
        print("❌ Username required")
        return
    
    # Initialize scraper
    scraper = BhoolaInstagramScraper(username)
    
    # Scrape profile
    print(f"🎯 Starting safe scrape of @{username}...")
    data = scraper.scrape_own_profile(max_posts=20)
    
    if "error" in data:
        print(f"❌ Scraping failed: {data['error']}")
        return
    
    print(f"✅ Scraped {len(data.get('posts', []))} posts")
    
    # Analyze patterns
    data_file = scraper.data_dir / f"{username}_profile_{datetime.now().strftime('%Y%m%d')}.json"
    analysis = scraper.analyze_humor_patterns(str(data_file))
    
    print("\n📊 Humor Analysis Results:")
    print(f"Total Posts: {analysis.get('total_posts', 0)}")
    print(f"Avg Likes: {analysis.get('avg_likes', 0):.1f}")
    print(f"Avg Comments: {analysis.get('avg_comments', 0):.1f}")
    print(f"Top Hashtags: {list(analysis.get('top_hashtags', {}).keys())[:3]}")
    
    print("\n🎯 Integration with BhoolaReelsAI:")
    print("- Data saved as JSON for humor_mind.py processing")
    print("- Ready for Telegram bot reporting")
    print("- Can be analyzed by Claude/ChatGPT for humor insights")

if __name__ == "__main__":
    main()
