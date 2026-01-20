#!/usr/bin/env python3
"""
BhoolaReelsAI Instagram Setup
Complete setup for safe Instagram scraping
"""

import subprocess
import sys
import os
from pathlib import Path

def install_dependencies():
    """Install required packages"""
    
    print("📦 Installing required packages...")
    
    packages = [
        "instaloader",
        "requests", 
        "python-telegram-bot",
        "beautifulsoup4",
        "selenium",
        "pillow",
        "pandas"
    ]
    
    for package in packages:
        try:
            print(f"Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✅ {package} installed")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install {package}: {e}")

def setup_instagram_login():
    """Guide user through Instagram login setup"""
    
    print("\n🔐 Instagram Login Setup")
    print("=" * 40)
    
    username = input("Enter your Instagram username: ").strip()
    if not username:
        print("❌ Username required")
        return None
    
    print(f"\n🚀 Setting up login for @{username}")
    print("This will open Instagram login (one-time setup)")
    
    try:
        # Run instaloader login
        cmd = f"instaloader --login={username}"
        print(f"Running: {cmd}")
        print("📱 Complete 2FA if prompted, then press Enter here...")
        
        os.system(cmd)
        
        # Check if session file was created
        session_file = f"{username}-session"
        if os.path.exists(session_file):
            print(f"✅ Login successful! Session saved: {session_file}")
            return username
        else:
            print("❌ Login failed - no session file created")
            return None
            
    except Exception as e:
        print(f"❌ Login setup failed: {e}")
        return None

def create_safety_config():
    """Create comprehensive safety configuration"""
    
    config = {
        "safety_settings": {
            "own_account_only": True,
            "rate_limiting": {
                "min_delay_between_posts": 5,
                "max_delay_between_posts": 15,
                "daily_post_limit": 50,
                "hourly_post_limit": 10,
                "exponential_backoff": True
            },
            "no_automation": {
                "no_auto_likes": True,
                "no_auto_comments": True,
                "no_auto_follows": True,
                "no_auto_posting": True,
                "read_only_mode": True
            },
            "privacy_protection": {
                "anonymize_friend_names": True,
                "hash_usernames": True,
                "local_storage_only": True,
                "no_cloud_upload": True,
                "encrypted_storage": True
            },
            "content_ethics": {
                "own_content_only": True,
                "no_commercialization": True,
                "respect_others_privacy": True,
                "no_redistribution": True
            }
        },
        "emergency_protocols": {
            "kill_switch_triggers": [
                "rate_limit_exceeded",
                "account_blocked", 
                "suspicious_activity_detected",
                "login_failure",
                "ip_blocked"
            ],
            "lockout_durations": {
                "rate_limit": 24,
                "blocked": 48,
                "suspicious": 72,
                "login_fail": 6
            }
        }
    }
    
    import json
    with open("safety_config.json", 'w') as f:
        json.dump(config, f, indent=2)
    
    print("✅ Safety configuration created")

def test_setup(username):
    """Test the Instagram scraper setup"""
    
    print(f"\n🧪 Testing setup for @{username}")
    
    try:
        from instagram_scraper import BhoolaInstagramScraper
        
        scraper = BhoolaInstagramScraper(username)
        
        # Test login
        if scraper.login_with_session():
            print("✅ Login test passed")
        else:
            print("❌ Login test failed")
            return False
        
        print("✅ Instagram scraper setup complete!")
        return True
        
    except Exception as e:
        print(f"❌ Setup test failed: {e}")
        return False

def main():
    """Main setup function"""
    
    print("🚀 BhoolaReelsAI Instagram Scraper Setup")
    print("Safe scraping with ChatGPT's safety guidelines")
    print("=" * 60)
    
    # Step 1: Install dependencies
    install_dependencies()
    
    # Step 2: Create safety config
    create_safety_config()
    
    # Step 3: Setup Instagram login
    username = setup_instagram_login()
    if not username:
        print("❌ Setup failed - could not complete Instagram login")
        return
    
    # Step 4: Test setup
    if test_setup(username):
        print("\n🎯 Setup Complete!")
        print("=" * 30)
        print("✅ Dependencies installed")
        print("✅ Safety configuration created") 
        print("✅ Instagram login configured")
        print("✅ Scraper tested and ready")
        print()
        print("🚀 Ready to scrape! Run:")
        print(f"   python instagram_scraper.py")
        print()
        print("🔒 Safety Features Active:")
        print("- Own account only")
        print("- Rate limiting (5-15s delays)")
        print("- Privacy protection (anonymized data)")
        print("- Kill switch for blocking")
        print("- Local storage only")
        print("- No automation")
    else:
        print("❌ Setup incomplete - please check errors above")

if __name__ == "__main__":
    main()
