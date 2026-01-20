#!/usr/bin/env python3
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
