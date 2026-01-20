#!/usr/bin/env python3
"""
Quick Telegram Bot Test
"""

import requests
import json

def test_telegram_bot():
    token = "7956759525:AAHKAIhAvftbVTEFaS4L954JjM-YHUwWvi0"
    
    try:
        # Test bot
        response = requests.get(f"https://api.telegram.org/bot{token}/getMe")
        data = response.json()
        
        if data.get('ok'):
            bot_info = data['result']
            print("✅ Telegram Bot Working!")
            print(f"📱 Bot Name: {bot_info.get('first_name')}")
            print(f"🤖 Username: @{bot_info.get('username')}")
            print(f"🔗 Bot ID: {bot_info.get('id')}")
            
            # Test sending a message (to get your user ID)
            print("\n📋 To get your user ID:")
            print("1. Send any message to @bhoolareels_bot")
            print("2. Check: https://api.telegram.org/bot7956759525:AAHKAIhAvftbVTEFaS4L954JjM-YHUwWvi0/getUpdates")
            
            return True
        else:
            print(f"❌ Bot test failed: {data}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing bot: {e}")
        return False

if __name__ == "__main__":
    test_telegram_bot()
