"""
BhoolaVibes Tracker - Main Entry Point
A revolutionary AI system that learns from social media consumption patterns
"""

import asyncio
import logging
from datetime import datetime
from src.telegram_bot import BhoolaVibesBot
from src.config_manager import ConfigManager
from src.data_manager import DataManager
from src.insight_engine import InsightEngine
from analyzers.analyzer_manager import AnalyzerManager

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/bhoola_vibes.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

async def main():
    """Main application entry point"""
    try:
        logger.info("🔥 Starting BhoolaVibes Tracker...")
        
        # Initialize components
        config = ConfigManager()
        data_manager = DataManager()
        
        # Initialize analyzer manager
        analyzer_manager = AnalyzerManager(config)
        data_manager.analyzer_manager = analyzer_manager  # Wire them together
        
        # Initialize insight engine
        insight_engine = InsightEngine(data_manager)
        
        # Initialize and start the Telegram bot
        bot = BhoolaVibesBot(config, data_manager, insight_engine)
        
        logger.info("✅ BhoolaVibes Tracker is running!")
        logger.info("📱 Forward reels to your Telegram bot to start learning")
        
        # Log analyzer status
        analyzer_status = analyzer_manager.get_analyzer_status()
        logger.info("🔍 Analyzer Status:")
        for name, status in analyzer_status.items():
            status_icon = "✅" if status['available'] else "⚠️"
            logger.info(f"  {status_icon} {name}: {'Available' if status['available'] else 'Dependencies missing'}")
        
        # Start the bot
        await bot.start_polling()
        
    except KeyboardInterrupt:
        logger.info("⏹️ BhoolaVibes Tracker stopped by user")
    except Exception as e:
        logger.error(f"❌ Error starting BhoolaVibes Tracker: {e}")
        raise

if __name__ == "__main__":
    # Create logs directory if it doesn't exist
    import os
    os.makedirs('logs', exist_ok=True)
    
    # Check if setup has been run
    if not os.path.exists('config/config.json'):
        print("❌ Configuration not found! Please run setup first:")
        print("python setup.py")
        exit(1)
    
    # Run the main application
    asyncio.run(main())
