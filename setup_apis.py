#!/usr/bin/env python3
"""
Instagram API & Telegram Bot Setup
Natural naming, no enhanced bullshit
"""

from telegram_bot import BhoolaTelegramBot
from humor_mind import BhoolaHumorMind  
from memory_bridge import BhoolaMemoryBridge

def setup_apis():
    """Setup Instagram and Telegram APIs"""
    
    print("🤖 Setting up Instagram API & Telegram Bot...")
    
    # Create .env template
    env_template = """
# Instagram API (Facebook Developer)
INSTAGRAM_ACCESS_TOKEN=your_instagram_access_token_here
INSTAGRAM_CLIENT_ID=your_client_id_here
INSTAGRAM_CLIENT_SECRET=your_client_secret_here

# Telegram Bot
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
TELEGRAM_CHAT_ID=your_chat_id_here

# Database
DATABASE_URL=sqlite:///bhoola_memory.db
"""
    
    env_file = "/Users/abhichauhan/Desktop/Core_Project/BhoolaReelsAI/.env"
    with open(env_file, 'w') as f:
        f.write(env_template)
    
    print(f"✅ Created {env_file}")
    print("📝 Edit the .env file with your actual API credentials")

if __name__ == "__main__":
    setup_apis()
