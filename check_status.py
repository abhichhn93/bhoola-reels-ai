#!/usr/bin/env python3
"""
BhoolaReelsAI Status Check
Check current status of Instagram API and Telegram bot setup
"""

import os
from pathlib import Path

def check_telegram_status():
    """Check Telegram bot status"""
    print("🤖 TELEGRAM BOT STATUS")
    print("=" * 40)
    
    # Check if telegram_bot.py exists and has key components
    if Path("telegram_bot.py").exists():
        print("✅ telegram_bot.py exists")
        
        with open("telegram_bot.py", "r") as f:
            content = f.read()
            if "EnhancedBhoolaBot" in content:
                print("✅ Main bot class found")
            if "TELEGRAM_BOT_TOKEN" in content:
                print("✅ Token configuration ready")
            else:
                print("⚠️  Need to add TELEGRAM_BOT_TOKEN")
    else:
        print("❌ telegram_bot.py missing")
    
    # Check for .env file
    if Path(".env").exists():
        print("✅ .env file exists")
    else:
        print("⚠️  .env file missing (use .env.template)")

def check_instagram_status():
    """Check Instagram API status"""
    print("\n📸 INSTAGRAM API STATUS")
    print("=" * 40)
    
    # Check requirements
    requirements_file = Path("requirements.txt")
    if requirements_file.exists():
        with open(requirements_file, "r") as f:
            content = f.read()
            if "instagrapi" in content:
                print("✅ Instagram API library in requirements")
            else:
                print("⚠️  Need to add instagrapi to requirements")
    
    # Check humor_mind.py for Instagram integration
    if Path("humor_mind.py").exists():
        print("✅ humor_mind.py exists")
        with open("humor_mind.py", "r") as f:
            content = f.read()
            if "instagram" in content.lower():
                print("✅ Instagram integration code present")
            else:
                print("⚠️  Instagram integration needs setup")
    else:
        print("❌ humor_mind.py missing")

def show_next_steps():
    """Show what needs to be done next"""
    print("\n🎯 NEXT STEPS")
    print("=" * 40)
    print("1. Create .env file with real credentials")
    print("2. Get Telegram bot token from @BotFather")
    print("3. Set up Instagram API credentials")
    print("4. Test both integrations")
    print("5. Deploy and start real-world testing")

if __name__ == "__main__":
    print("🔧 BhoolaReelsAI Status Check")
    print("=" * 50)
    
    check_telegram_status()
    check_instagram_status()
    show_next_steps()
    
    print("\n💡 Ready to proceed with API setup!")
