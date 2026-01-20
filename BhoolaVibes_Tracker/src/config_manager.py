"""
Configuration Manager for BhoolaVibes Tracker
Handles all configuration settings and environment variables
"""

import os
import json
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

class ConfigManager:
    """Manages configuration for the BhoolaVibes Tracker system"""
    
    def __init__(self, config_path: str = "config/config.json"):
        self.config_path = config_path
        self.config = self._load_config()
        self._validate_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file and environment variables"""
        default_config = {
            "telegram": {
                "bot_token": os.getenv("TELEGRAM_BOT_TOKEN", ""),
                "chat_id": os.getenv("TELEGRAM_CHAT_ID", "")
            },
            "analyzers": {
                "whisper_enabled": True,
                "ocr_enabled": True,
                "visual_analysis_enabled": False,  # Phase 2
                "music_analysis_enabled": False,   # Phase 2
                "comment_analysis_enabled": False  # Phase 3
            },
            "data": {
                "storage_path": "data/",
                "logs_path": "logs/",
                "max_file_size_mb": 50
            },
            "insights": {
                "daily_summary_enabled": True,
                "summary_time": "21:00",  # 9 PM
                "min_reels_for_insights": 3
            }
        }
        
        # Try to load from file if it exists
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    file_config = json.load(f)
                    # Merge with defaults
                    default_config.update(file_config)
                    logger.info(f"✅ Loaded config from {self.config_path}")
            except Exception as e:
                logger.warning(f"⚠️ Could not load config file: {e}")
        
        return default_config
    
    def _validate_config(self):
        """Validate essential configuration"""
        # Only validate token if we're not in test mode
        import sys
        if 'test_system' not in sys.argv[0]:
            if not self.config["telegram"]["bot_token"]:
                logger.error("❌ TELEGRAM_BOT_TOKEN is required!")
                raise ValueError("Please set TELEGRAM_BOT_TOKEN environment variable")
        
        # Create directories if they don't exist
        os.makedirs(self.config["data"]["storage_path"], exist_ok=True)
        os.makedirs(self.config["data"]["logs_path"], exist_ok=True)
    
    def get(self, key_path: str, default=None):
        """Get configuration value using dot notation (e.g., 'telegram.bot_token')"""
        keys = key_path.split('.')
        value = self.config
        
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        
        return value
    
    def save_config(self):
        """Save current configuration to file"""
        try:
            os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            logger.info(f"✅ Config saved to {self.config_path}")
        except Exception as e:
            logger.error(f"❌ Could not save config: {e}")
    
    def get_telegram_token(self) -> str:
        """Get Telegram bot token"""
        return self.config["telegram"]["bot_token"]
    
    def get_chat_id(self) -> str:
        """Get Telegram chat ID"""
        return self.config["telegram"]["chat_id"]
    
    def is_analyzer_enabled(self, analyzer_name: str) -> bool:
        """Check if a specific analyzer is enabled"""
        return self.config["analyzers"].get(f"{analyzer_name}_enabled", False)
    
    def get_storage_path(self) -> str:
        """Get storage path"""
        return self.config["data"]["storage_path"]
    
    def get_logs_path(self) -> str:
        """Get logs path"""
        return self.config["data"]["logs_path"]
