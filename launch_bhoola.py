#!/usr/bin/env python3
"""
Enhanced BhoolaReelsAI - Main Launcher
Integrates BhoolaMind v1.5, BhoolaVibes_Tracker, and Social Network Humor Intelligence
"""

import os
import sys
import asyncio
import logging
import argparse
from pathlib import Path
from datetime import datetime

# Set up the Python path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

def setup_logging():
    """Setup comprehensive logging"""
    log_dir = current_dir / "logs"
    log_dir.mkdir(exist_ok=True)
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_dir / f"bhoola_{datetime.now().strftime('%Y%m%d')}.log"),
            logging.StreamHandler()
        ]
    )
    
    logger = logging.getLogger(__name__)
    logger.info("Enhanced BhoolaReelsAI starting...")
    return logger

def check_dependencies():
    """Check if all required dependencies are available"""
    required_modules = [
        'sqlite3', 'asyncio', 'logging', 'json', 'datetime',
        'pathlib', 'typing', 'dataclasses'
    ]
    
    optional_modules = [
        'numpy', 'pandas', 'textblob', 'requests'
    ]
    
    missing_required = []
    missing_optional = []
    
    for module in required_modules:
        try:
            __import__(module)
        except ImportError:
            missing_required.append(module)
    
    for module in optional_modules:
        try:
            __import__(module)
        except ImportError:
            missing_optional.append(module)
    
    if missing_required:
        print(f"❌ Missing required modules: {', '.join(missing_required)}")
        return False
    
    if missing_optional:
        print(f"⚠️ Missing optional modules: {', '.join(missing_optional)}")
        print("Some features may be limited. Install with: pip install -r enhanced_requirements.txt")
    
    return True

def initialize_database():
    """Initialize the database"""
    try:
        from humor_mind import BhoolaHumorMind
        humor_mind = BhoolaHumorMind()
        print("✅ Database initialized")
        return True
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        return False

async def start_humor_intelligence():
    """Start the humor intelligence engine"""
    try:
        from humor_mind import BhoolaHumorMind
        humor_mind = BhoolaHumorMind()
        print("✅ Humor intelligence ready")
        return humor_mind
    except Exception as e:
        print(f"❌ Humor intelligence startup failed: {e}")
        return None

async def start_telegram_bot():
    """Start the Telegram bot"""
    try:
        from telegram_bot import EnhancedBhoolaBot
        bot = EnhancedBhoolaBot()
        print("✅ Telegram bot ready")
        return bot
    except Exception as e:
        print(f"❌ Telegram bot startup failed: {e}")
        return None

async def start_memory_middleware():
    """Start the memory middleware if available"""
    try:
        import memory_middleware
        print("✅ Memory middleware available")
        # Note: In production, this would run in a separate process
        return True
    except Exception as e:
        print(f"⚠️ Memory middleware not available: {e}")
        return False

async def run_interactive_mode():
    """Run in interactive mode"""
    print("\n🎭 Starting Enhanced BhoolaReelsAI Interactive Mode")
    print("=" * 50)
    
    # Start memory middleware in background
    middleware_task = asyncio.create_task(start_memory_middleware())
    
    # Initialize components
    humor_mind = await start_humor_intelligence()
    bot = await start_telegram_bot()
    
    if not humor_mind:
        print("❌ Failed to initialize humor intelligence")
        return
    
    print("\nAvailable commands:")
    print("1. analyze <content> - Analyze humor content")
    print("2. report - Get daily humor report")
    print("3. demo - Run demonstration")
    print("4. quit - Exit")
    
    while True:
        try:
            user_input = input("\n>>> ").strip()
            
            if user_input.lower() == 'quit':
                break
            elif user_input.lower() == 'demo':
                await run_demo(humor_mind)
            elif user_input.startswith('analyze '):
                content = user_input[8:]
                result = await humor_mind.process_content(content)
                print(f"\nResult:\n{result}")
            elif user_input.lower() == 'report':
                report = await humor_mind.get_daily_insights()
                print(f"\nReport:\n{report}")
            elif user_input.lower() in ['help', '?']:
                print("\nCommands: analyze <content>, report, demo, quit")
            else:
                print("Unknown command. Type 'help' for available commands.")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")

async def run_demo(humor_mind):
    """Run a demonstration of the system"""
    print("\n🚀 Running Enhanced BhoolaReelsAI Demo")
    print("=" * 40)
    
    demo_content = [
        "Just realized my phone's autocorrect changed 'duck' to something else... again! 🦆",
        "Me: I'll sleep early tonight. Also me at 2 AM: Let me just watch one more video...",
        "When you're an adult and realize you can eat ice cream for breakfast... liberation! 🍦",
        "My code works perfectly... until someone else tries to use it 😅",
        "That moment when you find a bug in your own code from 2 years ago and think 'Who wrote this?'"
    ]
    
    for i, content in enumerate(demo_content, 1):
        print(f"\n--- Content {i} ---")
        print(f"Text: {content}")
        
        result = await humor_mind.process_content(content)
        print(f"Analysis: {result}")
        
        # Simulate friend feedback
        humor_mind.log_interaction_feedback(
            content_id=f"demo_{i}",
            friend_id="close_friend_1",
            reaction_type="like",
            sentiment=0.8
        )
    
    print("\n📊 Generating insights...")
    insights = await humor_mind.get_daily_insights()
    print(f"Insights: {insights}")
    
    print("\n✅ Demo completed!")

async def run_bot_mode():
    """Run the Telegram bot continuously"""
    print("\n🤖 Starting Enhanced Telegram Bot...")
    
    # Start memory middleware in background
    middleware_task = asyncio.create_task(start_memory_middleware())
    
    bot = await start_telegram_bot()
    if bot:
        await bot.start_bot()
    else:
        print("❌ Failed to start bot")

async def run_analysis_mode(content_file: str):
    """Run in batch analysis mode"""
    print(f"\n📊 Analyzing content from: {content_file}")
    
    if not os.path.exists(content_file):
        print(f"❌ File not found: {content_file}")
        return
    
    # Start memory middleware in background
    middleware_task = asyncio.create_task(start_memory_middleware())
    
    humor_mind = await start_humor_intelligence()
    if not humor_mind:
        print("❌ Failed to initialize humor intelligence")
        return
    
    try:
        with open(content_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        print("Processing content...")
        result = await humor_mind.process_content(content)
        print(f"\nAnalysis Result:\n{result}")
        
    except Exception as e:
        print(f"❌ Analysis failed: {e}")

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="Enhanced BhoolaReelsAI")
    parser.add_argument('mode', choices=['interactive', 'bot', 'analysis', 'setup'],
                       help='Mode to run in')
    parser.add_argument('--file', help='File for analysis mode')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose logging')
    
    args = parser.parse_args()
    
    # Setup logging
    logger = setup_logging()
    if args.verbose:
        logger.setLevel(logging.DEBUG)
    
    # Display header
    print("🎭 Enhanced BhoolaReelsAI v1.5")
    print("Social Network Humor Intelligence System")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        return 1
    
    # Initialize database
    if not initialize_database():
        return 1
    
    # Run based on mode
    try:
        if args.mode == 'interactive':
            asyncio.run(run_interactive_mode())
        elif args.mode == 'bot':
            asyncio.run(run_bot_mode())
        elif args.mode == 'analysis':
            if not args.file:
                print("❌ Analysis mode requires --file argument")
                return 1
            asyncio.run(run_analysis_mode(args.file))
        elif args.mode == 'setup':
            print("✅ Setup completed! Database and components initialized.")
            print("\nNext steps:")
            print("1. Run: python launch_bhoola.py interactive")
            print("2. Try: python launch_bhoola.py bot")
            print("3. Analyze: python launch_bhoola.py analysis --file content.txt")
        
        return 0
        
    except Exception as e:
        logger.error(f"Application error: {e}")
        return 1

if __name__ == "__main__":
    exit(main())
