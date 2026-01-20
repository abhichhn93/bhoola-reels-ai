#!/usr/bin/env python3
"""
BhoolaVibes Tracker Enhancement Script
Adds missing features to match Claude's advanced requirements
"""

import os
import sys
import subprocess
import json
from pathlib import Path

def install_phase2_dependencies():
    """Install Phase 2 dependencies for advanced analysis"""
    print("🚀 Installing Phase 2 Dependencies...")
    
    phase2_packages = [
        "openai-whisper",  # Audio transcription
        "pytesseract",     # OCR text extraction
        "opencv-python",   # Visual analysis
        "pillow",          # Image processing
        "librosa",         # Music analysis
        "nltk",            # Natural language processing
        "textblob",        # Sentiment analysis
        "scikit-learn",    # Machine learning
        "transformers",    # Advanced NLP
    ]
    
    for package in phase2_packages:
        try:
            print(f"Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✅ {package} installed")
        except subprocess.CalledProcessError as e:
            print(f"⚠️ Failed to install {package}: {e}")
    
    print("✅ Phase 2 dependencies installation complete!")

def setup_telegram_bot():
    """Guide user through Telegram bot setup"""
    print("\n🤖 Telegram Bot Setup")
    print("=" * 50)
    print("1. Open Telegram and search for '@BotFather'")
    print("2. Send /newbot and follow instructions")
    print("3. Copy the bot token you receive")
    print("4. Send a message to your new bot")
    print("5. Visit: https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates")
    print("6. Find your chat_id in the response")
    print()
    
    bot_token = input("Enter your Telegram Bot Token: ").strip()
    chat_id = input("Enter your Chat ID (optional): ").strip()
    
    # Create .env file
    env_content = f"""# BhoolaVibes Tracker Environment Variables
TELEGRAM_BOT_TOKEN={bot_token}
TELEGRAM_CHAT_ID={chat_id}

# Optional API Keys (for advanced features)
# OPENAI_API_KEY=your_openai_key_here
# GOOGLE_CLOUD_API_KEY=your_google_key_here
"""
    
    with open(".env", "w") as f:
        f.write(env_content)
    
    print("✅ Environment variables saved to .env")
    return bot_token, chat_id

def create_enhanced_config():
    """Create enhanced configuration file"""
    config = {
        "version": "1.5",
        "telegram": {
            "auto_insights": True,
            "daily_report_time": "21:00",
            "top_insights_count": 10
        },
        "analyzers": {
            "basic_analyzer": True,
            "audio_analyzer": True,
            "visual_analyzer": True,
            "comment_analyzer": True,
            "auto_categorization": True
        },
        "features": {
            "auto_category_extraction": True,
            "daily_top10_reports": True,
            "voice_feedback": True,
            "cultural_context": True,
            "humor_learning": True
        },
        "data": {
            "backup_enabled": True,
            "backup_interval_hours": 24,
            "max_storage_gb": 5
        },
        "ai": {
            "humor_database_sync": True,
            "cross_ai_learning": True,
            "pattern_recognition": True
        }
    }
    
    os.makedirs("config", exist_ok=True)
    with open("config/enhanced_config.json", "w") as f:
        json.dump(config, f, indent=2)
    
    print("✅ Enhanced configuration created")

def create_daily_automation():
    """Create daily automation script"""
    automation_script = '''#!/usr/bin/env python3
"""
Daily Automation for BhoolaVibes Tracker
Generates and sends daily top-10 insights via Telegram
"""

import asyncio
import json
import logging
from datetime import datetime, timedelta
from src.config_manager import ConfigManager
from src.data_manager import DataManager
from src.insight_engine import InsightEngine
from src.telegram_bot import BhoolaVibesBot

async def generate_daily_report():
    """Generate and send daily top-10 insights"""
    try:
        config = ConfigManager()
        data_manager = DataManager()
        insight_engine = InsightEngine(data_manager)
        
        # Get all users
        users = await data_manager.get_active_users()
        
        for user_id in users:
            # Generate insights for the day
            insights = await insight_engine.generate_daily_top10(user_id)
            
            if insights:
                # Format report
                report = f"""
🔥 **Daily BhoolaVibes Report** - {datetime.now().strftime('%B %d, %Y')}

{insights}

Keep tracking your creative DNA! 🚀
                """
                
                # Send via Telegram (would need bot instance)
                print(f"Generated report for user {user_id}")
                print(report)
        
    except Exception as e:
        logging.error(f"Daily automation failed: {e}")

if __name__ == "__main__":
    asyncio.run(generate_daily_report())
'''
    
    with open("daily_automation.py", "w") as f:
        f.write(automation_script)
    
    print("✅ Daily automation script created")

def main():
    """Main enhancement process"""
    print("🔥 BhoolaVibes Tracker Enhancement")
    print("=" * 50)
    print("Adding missing features to match Claude's advanced requirements...")
    print()
    
    # Step 1: Install dependencies
    install_phase2 = input("Install Phase 2 dependencies (Whisper, OCR, etc.)? [y/N]: ").lower() == 'y'
    if install_phase2:
        install_phase2_dependencies()
    
    # Step 2: Setup Telegram bot
    setup_bot = input("\\nSetup Telegram bot configuration? [y/N]: ").lower() == 'y'
    if setup_bot:
        setup_telegram_bot()
    
    # Step 3: Create enhanced config
    create_enhanced_config()
    
    # Step 4: Create automation
    create_daily_automation()
    
    print("\\n🎉 Enhancement Complete!")
    print("=" * 50)
    print("Next steps:")
    print("1. Run: python test_system.py")
    print("2. Start bot: python main.py")
    print("3. Forward Instagram reels to your bot")
    print("4. Rate and tag content")
    print("5. Get daily insights!")

if __name__ == "__main__":
    main()
