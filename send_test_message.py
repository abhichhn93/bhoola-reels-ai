#!/usr/bin/env python3
"""
Send test message to Telegram
"""

import requests

def send_test_message():
    token = "7956759525:AAHKAIhAvftbVTEFaS4L954JjM-YHUwWvi0"
    chat_id = "750301310"
    
    message = """🎉 BhoolaReelsAI Setup Complete!

✅ Instagram scraper ready
✅ Telegram bot connected  
✅ Humor analysis engine active

🚀 Ready to analyze your Instagram content!"""

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "Markdown"
    }
    
    try:
        response = requests.post(url, json=data)
        result = response.json()
        
        if result.get('ok'):
            print("✅ Telegram message sent successfully!")
            print("📱 Check your phone - you should have received the message!")
            return True
        else:
            print(f"❌ Message failed: {result}")
            return False
            
    except Exception as e:
        print(f"❌ Error sending message: {e}")
        return False

if __name__ == "__main__":
    send_test_message()
