#!/usr/bin/env python3
"""
BhoolaReelsAI Credentials Setup
Interactive script to set up Instagram and Telegram API credentials
"""

import os
import sys
from pathlib import Path

def check_existing_credentials():
    """Check what credentials are already set"""
    
    env_file = Path(".env")
    if not env_file.exists():
        print("❌ No .env file found")
        return {}
    
    credentials = {}
    with open(env_file, 'r') as f:
        for line in f:
            if '=' in line and not line.startswith('#'):
                key, value = line.strip().split('=', 1)
                if value and value != 'your_telegram_bot_token_here' and 'your_' not in value:
                    credentials[key] = value
    
    return credentials

def setup_telegram_bot():
    """Guide user through Telegram bot setup"""
    
    print("\n🤖 TELEGRAM BOT SETUP")
    print("=" * 40)
    print("1. Open Telegram and message @BotFather")
    print("2. Send /newbot")
    print("3. Choose a name for your bot (e.g., 'BhoolaReelsBot')")
    print("4. Choose a username ending in 'bot' (e.g., 'bhoola_reels_bot')")
    print("5. Copy the token that looks like: 123456789:ABCdefGhIjKlMnOpQrStUvWxYz")
    print()
    
    token = input("Enter your bot token (or 'skip'): ").strip()
    if token.lower() == 'skip':
        return None, None
    
    username = input("Enter your bot username: ").strip()
    
    print("\n📱 GET YOUR USER ID:")
    print("1. Send a message to your bot")
    print(f"2. Visit: https://api.telegram.org/bot{token}/getUpdates")
    print("3. Look for 'from':{'id': YOUR_ID}")
    print()
    
    user_id = input("Enter your Telegram user ID (or 'skip'): ").strip()
    if user_id.lower() == 'skip':
        user_id = None
    
    return token, username, user_id

def setup_instagram_api():
    """Guide user through Instagram API setup"""
    
    print("\n📸 INSTAGRAM API SETUP")
    print("=" * 40)
    print("1. Go to https://developers.facebook.com/")
    print("2. Create a new app")
    print("3. Add Instagram Basic Display product")
    print("4. Generate access token")
    print()
    
    app_id = input("Enter Facebook App ID (or 'skip'): ").strip()
    if app_id.lower() == 'skip':
        return None, None, None, None
    
    app_secret = input("Enter Facebook App Secret: ").strip()
    access_token = input("Enter Instagram Access Token: ").strip()
    user_id = input("Enter Instagram User ID: ").strip()
    
    return app_id, app_secret, access_token, user_id

def update_env_file(credentials):
    """Update .env file with new credentials"""
    
    env_file = Path(".env")
    
    # Read current file
    lines = []
    if env_file.exists():
        with open(env_file, 'r') as f:
            lines = f.readlines()
    
    # Update credentials
    updated_lines = []
    for line in lines:
        if '=' in line and not line.startswith('#'):
            key = line.split('=')[0]
            if key in credentials:
                updated_lines.append(f"{key}={credentials[key]}\n")
            else:
                updated_lines.append(line)
        else:
            updated_lines.append(line)
    
    # Write back
    with open(env_file, 'w') as f:
        f.writelines(updated_lines)
    
    print(f"✅ Updated .env file with {len(credentials)} credentials")

def test_telegram_connection(token):
    """Test Telegram bot connection"""
    
    try:
        import requests
        response = requests.get(f"https://api.telegram.org/bot{token}/getMe")
        if response.status_code == 200:
            data = response.json()
            if data['ok']:
                print(f"✅ Telegram bot connected: {data['result']['first_name']}")
                return True
        print("❌ Telegram bot connection failed")
        return False
    except Exception as e:
        print(f"❌ Error testing Telegram: {e}")
        return False

def main():
    """Main setup function"""
    
    print("🚀 BhoolaReelsAI API Credentials Setup")
    print("=" * 50)
    
    # Check existing
    existing = check_existing_credentials()
    if existing:
        print(f"✅ Found {len(existing)} existing credentials:")
        for key in existing.keys():
            print(f"  - {key}")
        print()
        
        choice = input("Update credentials? (y/n): ").strip().lower()
        if choice != 'y':
            print("Skipping setup")
            return
    
    new_credentials = {}
    
    # Telegram setup
    telegram_data = setup_telegram_bot()
    if telegram_data and telegram_data[0]:
        token, username, user_id = telegram_data
        new_credentials['TELEGRAM_BOT_TOKEN'] = token
        if username:
            new_credentials['TELEGRAM_BOT_USERNAME'] = username
        if user_id:
            new_credentials['TELEGRAM_ADMIN_ID'] = user_id
        
        # Test connection
        print("\n🧪 Testing Telegram connection...")
        test_telegram_connection(token)
    
    # Instagram setup
    instagram_data = setup_instagram_api()
    if instagram_data and instagram_data[0]:
        app_id, app_secret, access_token, user_id = instagram_data
        new_credentials['FACEBOOK_APP_ID'] = app_id
        new_credentials['FACEBOOK_APP_SECRET'] = app_secret
        new_credentials['INSTAGRAM_ACCESS_TOKEN'] = access_token
        new_credentials['INSTAGRAM_USER_ID'] = user_id
    
    # Update file
    if new_credentials:
        update_env_file(new_credentials)
        print(f"\n✅ Setup complete! Added {len(new_credentials)} credentials")
        
        print("\n🎯 Next steps:")
        print("1. Run: python launch_bhoola.py --mode bot")
        print("2. Test your Telegram bot")
        print("3. Check Instagram data fetching")
    else:
        print("No credentials were configured")
    
    print("\n🔒 Remember: Never commit .env to git!")

if __name__ == "__main__":
    main()
