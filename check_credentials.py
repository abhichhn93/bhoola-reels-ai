#!/usr/bin/env python3
"""
Check what Instagram & Telegram credentials are actually configured
"""

import os
from pathlib import Path

def check_real_credentials():
    """Check the actual API credentials we need"""
    
    env_file = Path(".env")
    
    # The REAL credentials we need for APIs
    required_creds = {
        'TELEGRAM_BOT_TOKEN': 'Get from @BotFather on Telegram',
        'TELEGRAM_ADMIN_ID': 'Your Telegram user ID', 
        'FACEBOOK_APP_ID': 'From Facebook Developer Console',
        'FACEBOOK_APP_SECRET': 'From Facebook Developer Console',
        'INSTAGRAM_ACCESS_TOKEN': 'From Facebook/Instagram API',
        'INSTAGRAM_USER_ID': 'Your Instagram user ID'
    }
    
    print("🔍 CHECKING REAL API CREDENTIALS")
    print("=" * 50)
    
    if not env_file.exists():
        print("❌ No .env file found")
        return
    
    # Read current values
    current_values = {}
    with open(env_file, 'r') as f:
        for line in f:
            if '=' in line and not line.startswith('#'):
                key, value = line.strip().split('=', 1)
                current_values[key] = value
    
    print("📋 API CREDENTIALS STATUS:")
    print()
    
    all_configured = True
    
    for cred, description in required_creds.items():
        current = current_values.get(cred, 'NOT_FOUND')
        
        if current == 'NOT_FOUND' or 'your_' in current or current == '':
            status = "❌ MISSING"
            all_configured = False
        else:
            status = "✅ CONFIGURED"
            # Hide sensitive data
            if len(current) > 10:
                current = current[:8] + "..."
        
        print(f"{cred:25} {status:15} {description}")
        if current != 'NOT_FOUND' and 'your_' not in current:
            print(f"                          Current: {current}")
        print()
    
    print("=" * 50)
    
    if all_configured:
        print("✅ ALL CREDENTIALS CONFIGURED!")
        print("Ready to run: python launch_bhoola.py --mode bot")
    else:
        print("❌ MISSING REAL API CREDENTIALS")
        print("\n🎯 TO GET STARTED:")
        print("1. TELEGRAM BOT:")
        print("   - Message @BotFather on Telegram")
        print("   - Send /newbot and follow instructions")
        print("   - Get your bot token")
        print()
        print("2. INSTAGRAM API:")
        print("   - Go to https://developers.facebook.com/")
        print("   - Create app, add Instagram Basic Display")
        print("   - Generate access token")
        print()
        print("3. UPDATE .env FILE:")
        print("   - Replace 'your_telegram_bot_token_here' with real token")
        print("   - Replace 'your_facebook_app_id' with real app ID")
        print("   - etc.")

if __name__ == "__main__":
    check_real_credentials()
