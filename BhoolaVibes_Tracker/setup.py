"""
Setup script for BhoolaVibes Tracker
Installs dependencies and configures the system
"""

import os
import sys
import subprocess
import json
from pathlib import Path

def install_requirements():
    """Install required packages"""
    requirements = [
        "python-telegram-bot>=20.0",
        "python-dotenv",
        "aiofiles",
        "asyncio",
    ]
    
    print("📦 Installing required packages...")
    for package in requirements:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✅ Installed {package}")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install {package}: {e}")
            return False
    
    return True

def create_directories():
    """Create necessary directories"""
    directories = [
        "data/reels",
        "data/users", 
        "data/ratings",
        "data/insights",
        "logs",
        "config",
        "analyzers"
    ]
    
    print("📁 Creating directories...")
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✅ Created {directory}/")

def setup_config():
    """Setup configuration"""
    print("\n🔧 Setting up configuration...")
    
    # Get bot token
    bot_token = input("Enter your Telegram Bot Token (get from @BotFather): ").strip()
    if not bot_token:
        print("❌ Bot token is required!")
        return False
    
    # Optional chat ID
    chat_id = input("Enter your Telegram Chat ID (optional, leave blank for auto-detect): ").strip()
    
    # Create config
    config = {
        "telegram": {
            "bot_token": bot_token,
            "chat_id": chat_id
        },
        "analyzers": {
            "whisper_enabled": True,
            "ocr_enabled": True,
            "visual_analysis_enabled": False,
            "music_analysis_enabled": False,
            "comment_analysis_enabled": False
        },
        "data": {
            "storage_path": "data/",
            "logs_path": "logs/",
            "max_file_size_mb": 50
        },
        "insights": {
            "daily_summary_enabled": True,
            "summary_time": "21:00",
            "min_reels_for_insights": 3
        }
    }
    
    # Save config
    with open("config/config.json", "w") as f:
        json.dump(config, f, indent=2)
    
    print("✅ Configuration saved!")
    return True

def create_env_file():
    """Create .env file for environment variables"""
    print("\n📝 Creating .env file...")
    
    env_content = """# BhoolaVibes Tracker Environment Variables
# You can set these here or in your system environment

# Telegram Bot Configuration
# TELEGRAM_BOT_TOKEN=your_bot_token_here
# TELEGRAM_CHAT_ID=your_chat_id_here

# Optional: Set log level (DEBUG, INFO, WARNING, ERROR)
# LOG_LEVEL=INFO
"""
    
    with open(".env", "w") as f:
        f.write(env_content)
    
    print("✅ Created .env file")

def create_gitignore():
    """Create .gitignore file"""
    gitignore_content = """# BhoolaVibes Tracker - Files to ignore

# Configuration and secrets
config/config.json
.env

# Data and logs
data/
logs/
*.log

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Temporary files
*.tmp
*.temp
"""
    
    with open(".gitignore", "w") as f:
        f.write(gitignore_content)
    
    print("✅ Created .gitignore")

def main():
    """Main setup function"""
    print("🔥 BhoolaVibes Tracker Setup")
    print("=" * 40)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required!")
        return
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    
    # Install requirements
    if not install_requirements():
        print("❌ Failed to install requirements")
        return
    
    # Create directories
    create_directories()
    
    # Create additional files
    create_env_file()
    create_gitignore()
    
    # Setup configuration
    if not setup_config():
        print("❌ Configuration setup failed")
        return
    
    print("\n" + "=" * 40)
    print("🎉 Setup complete!")
    print("\n📋 Next steps:")
    print("1. Start the bot: python main.py")
    print("2. Open Telegram and find your bot")
    print("3. Send /start to initialize")
    print("4. Forward Instagram reels to start learning!")
    print("\n💡 Tips:")
    print("• Rate reels 1-5 stars for better insights")
    print("• Use tags like #funny #deep #cringe")
    print("• Check /stats and /insights regularly")
    print("• All data stays on your Mac - 100% private!")

if __name__ == "__main__":
    main()
