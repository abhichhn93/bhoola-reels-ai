#!/usr/bin/env python3
"""
API Credentials Setup Guide
Step-by-step guide to get your Instagram and Telegram APIs working
"""

import os
from pathlib import Path

def telegram_setup_guide():
    """Guide for Telegram bot setup"""
    print("🤖 TELEGRAM BOT SETUP")
    print("=" * 50)
    print()
    print("1. Open Telegram and search for @BotFather")
    print("2. Start a chat and send: /newbot")
    print("3. Choose a name for your bot (e.g., 'BhoolaReelsBot')")
    print("4. Choose a username (must end in 'bot', e.g., 'bhoolareeels_bot')")
    print("5. BotFather will give you a token like: 123456789:ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    print("6. Copy this token and paste it in your .env file")
    print()
    print("Example .env entry:")
    print("TELEGRAM_BOT_TOKEN=123456789:ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    print()

def instagram_setup_guide():
    """Guide for Instagram API setup"""
    print("📸 INSTAGRAM API SETUP")
    print("=" * 50)
    print()
    print("Option 1: Instagram Basic Display API (Recommended)")
    print("1. Go to https://developers.facebook.com/")
    print("2. Create a new app")
    print("3. Add Instagram Basic Display product")
    print("4. Get your App ID, App Secret, and Access Token")
    print()
    print("Option 2: Use your Instagram username/password (Simple)")
    print("1. Just use your regular Instagram login")
    print("2. Add to .env file (less secure but works)")
    print()
    print("Example .env entries:")
    print("# Option 1 (API)")
    print("INSTAGRAM_ACCESS_TOKEN=your_access_token_here")
    print("INSTAGRAM_APP_ID=your_app_id_here")
    print("INSTAGRAM_APP_SECRET=your_app_secret_here")
    print()
    print("# Option 2 (Username/Password)")
    print("INSTAGRAM_USERNAME=your_username")
    print("INSTAGRAM_PASSWORD=your_password")
    print()

def test_setup():
    """Test the current setup"""
    print("🧪 TESTING CURRENT SETUP")
    print("=" * 50)
    
    env_file = Path(".env")
    if not env_file.exists():
        print("❌ .env file not found")
        return
    
    with open(env_file, "r") as f:
        content = f.read()
    
    # Check Telegram
    if "TELEGRAM_BOT_TOKEN" in content and len(content.split("TELEGRAM_BOT_TOKEN=")[1].split("\n")[0].strip()) > 10:
        print("✅ Telegram token configured")
    else:
        print("⚠️  Telegram token missing or incomplete")
    
    # Check Instagram
    if "INSTAGRAM_USERNAME" in content or "INSTAGRAM_ACCESS_TOKEN" in content:
        print("✅ Instagram credentials configured")
    else:
        print("⚠️  Instagram credentials missing")

def create_test_script():
    """Create a test script to verify APIs work"""
    test_script = '''#!/usr/bin/env python3
"""
Quick API Test
Test if your Telegram and Instagram APIs are working
"""

import os
from dotenv import load_dotenv

load_dotenv()

def test_telegram():
    """Test Telegram bot token"""
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        print("❌ No Telegram token found")
        return False
    
    try:
        import requests
        response = requests.get(f"https://api.telegram.org/bot{token}/getMe")
        if response.status_code == 200:
            bot_info = response.json()
            print(f"✅ Telegram bot working: {bot_info['result']['username']}")
            return True
        else:
            print("❌ Telegram token invalid")
            return False
    except Exception as e:
        print(f"❌ Telegram test failed: {e}")
        return False

def test_instagram():
    """Test Instagram credentials"""
    username = os.getenv("INSTAGRAM_USERNAME")
    password = os.getenv("INSTAGRAM_PASSWORD")
    
    if not username:
        print("⚠️  Instagram credentials not configured")
        return False
    
    try:
        from instagrapi import Client
        cl = Client()
        cl.login(username, password)
        user_info = cl.user_info_by_username(username)
        print(f"✅ Instagram working: @{user_info.username}")
        return True
    except Exception as e:
        print(f"❌ Instagram test failed: {e}")
        return False

if __name__ == "__main__":
    print("🧪 API Testing...")
    telegram_ok = test_telegram()
    instagram_ok = test_instagram()
    
    if telegram_ok and instagram_ok:
        print("🎉 All APIs working! Ready to launch BhoolaReelsAI")
    else:
        print("⚠️  Some APIs need setup. Check the credentials guide.")
'''
    
    with open("test_apis.py", "w") as f:
        f.write(test_script)
    
    print("📝 Created test_apis.py - run this to test your setup")

if __name__ == "__main__":
    print("🚀 BhoolaReelsAI API Setup Guide")
    print("=" * 60)
    print()
    
    telegram_setup_guide()
    print()
    instagram_setup_guide()
    print()
    test_setup()
    print()
    create_test_script()
    
    print()
    print("🎯 SUMMARY:")
    print("1. Follow the guides above to get your API credentials")
    print("2. Edit the .env file with your tokens")
    print("3. Run: python test_apis.py")
    print("4. If tests pass, run: python launch_bhoola.py")
    print()
    print("💡 Your project is ready - just needs real credentials!")
