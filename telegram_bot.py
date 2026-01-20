"""
Enhanced Telegram Bot for BhoolaVibes Tracker with Humor Intelligence
Integrates with the existing BhoolaVibes_Tracker and enhanced humor analysis
"""

import asyncio
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import json
from pathlib import Path
import re

# Import existing BhoolaVibes components
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'BhoolaVibes_Tracker'))

try:
    from BhoolaVibes_Tracker.src.config_manager import ConfigManager
    from BhoolaVibes_Tracker.src.data_manager import DataManager
    from BhoolaVibes_Tracker.analyzers.analyzer_manager import AnalyzerManager
    BHOOLA_VIBES_AVAILABLE = True
except ImportError:
    # Fallback dummy classes if BhoolaVibes_Tracker is not available
    class ConfigManager:
        def __init__(self): pass
    class DataManager:
        def __init__(self): pass
    class AnalyzerManager:
        def __init__(self, config): pass
    BHOOLA_VIBES_AVAILABLE = False

# Import our enhanced humor intelligence
from humor_mind import BhoolaHumorMind, EnhancedBhoolamindDB, HumorVector

class EnhancedBhoolaBot:
    """Enhanced Telegram bot with humor intelligence and social tracking"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
        # Initialize BhoolaVibes components if available
        if BHOOLA_VIBES_AVAILABLE:
            self.config = ConfigManager()
            self.data_manager = DataManager()
            self.analyzer_manager = AnalyzerManager(self.config)
            self.data_manager.analyzer_manager = self.analyzer_manager
            self.logger.info("BhoolaVibes_Tracker integration enabled")
        else:
            self.config = ConfigManager()
            self.data_manager = DataManager()
            self.analyzer_manager = AnalyzerManager(self.config)
            self.logger.info("BhoolaVibes_Tracker not available, using fallback")
        
        # Initialize humor intelligence
        self.humor_mind = BhoolaHumorMind()
        self.humor_db = EnhancedBhoolamindDB()
        
        # Bot state
        self.user_context = {}
        self.learning_mode = False
        
        self.logger.info("Enhanced BhoolaBot initialized")
    
    async def start_bot(self):
        """Start the enhanced Telegram bot"""
        # Initialize components
        await self._initialize_humor_system()
        
        # Start bot polling (simplified for demo)
        self.logger.info("🤖 Enhanced BhoolaBot is ready!")
        self.logger.info("Features available:")
        self.logger.info("📱 Instagram Reel Analysis")
        self.logger.info("🎭 Humor Intelligence")
        self.logger.info("👥 Social Network Tracking")
        self.logger.info("📊 Daily Insights & Reports")
        
        # Start command processing loop
        await self._command_loop()
    
    async def _initialize_humor_system(self):
        """Initialize the humor intelligence system"""
        self.humor_mind.initialize_friends()
        self.logger.info("Humor intelligence system initialized")
    
    async def _command_loop(self):
        """Main command processing loop (simulation)"""
        print("\\n🤖 Enhanced BhoolaBot Started!")
        print("Type 'help' for commands or 'quit' to exit")
        
        while True:
            try:
                user_input = input("\\n>>> ").strip()
                
                if user_input.lower() == 'quit':
                    break
                
                response = await self.process_message(user_input)
                print(f"Bot: {response}")
                
            except KeyboardInterrupt:
                print("\\n👋 Bot stopped")
                break
            except Exception as e:
                print(f"Error: {e}")
    
    async def process_message(self, message: str) -> str:
        """Process incoming message and return response"""
        message = message.strip()
        
        # Command handling
        if message.startswith('/'):
            return await self._handle_command(message)
        
        # URL handling (Instagram, etc.)
        if 'instagram.com' in message or 'reel' in message.lower():
            return await self._handle_reel_analysis(message)
        
        # Humor analysis for text content
        if len(message) > 10:
            return await self._handle_humor_analysis(message)
        
        return await self._handle_general_message(message)
    
    async def _handle_command(self, command: str) -> str:
        """Handle bot commands"""
        parts = command.split()
        cmd = parts[0].lower()
        
        if cmd == '/help':
            return self._get_help_text()
        
        elif cmd == '/analyze':
            if len(parts) > 1:
                content = ' '.join(parts[1:])
                return await self.humor_mind.process_content(content)
            return "Please provide content to analyze. Usage: /analyze <content>"
        
        elif cmd == '/report':
            return await self.humor_mind.get_daily_insights()
        
        elif cmd == '/friends':
            return await self._handle_friends_command(parts)
        
        elif cmd == '/feedback':
            return await self._handle_feedback_command(parts)
        
        elif cmd == '/insights':
            return await self._get_humor_insights()
        
        elif cmd == '/learning':
            self.learning_mode = not self.learning_mode
            mode = "ON" if self.learning_mode else "OFF"
            return f"🧠 Learning mode: {mode}"
        
        elif cmd == '/stats':
            return await self._get_user_stats()
        
        else:
            return f"Unknown command: {cmd}. Type /help for available commands."
    
    async def _handle_reel_analysis(self, message: str) -> str:
        """Handle Instagram reel analysis"""
        self.logger.info(f"Analyzing reel: {message}")
        
        # Extract URL if present
        url_pattern = r'https?://[^\\s]+'
        urls = re.findall(url_pattern, message)
        
        if urls:
            url = urls[0]
            
            # Use existing BhoolaVibes analyzer
            try:
                # Simulate reel analysis (in real implementation, use actual analyzer)
                analysis_result = {
                    'url': url,
                    'humor_type': 'observational',
                    'engagement_score': 0.75,
                    'cultural_context': 'indian_urban',
                    'safety_score': 0.8
                }
                
                # Store in enhanced database
                content_id = f"reel_{datetime.now().timestamp()}"
                
                # Create humor vector
                humor_vector = HumorVector(
                    content_id=content_id,
                    humor_type=analysis_result['humor_type'],
                    cultural_context=analysis_result['cultural_context'],
                    relationship_appropriateness=analysis_result['safety_score'],
                    social_impact_score=analysis_result['engagement_score'],
                    engagement_metrics={'url': url},
                    timestamp=datetime.now()
                )
                
                self.humor_db.add_humor_vector(humor_vector)
                
                response = f"📱 **REEL ANALYSIS**\\n\\n"
                response += f"🎭 Humor Type: {analysis_result['humor_type'].title()}\\n"
                response += f"🌍 Cultural Context: {analysis_result['cultural_context']}\\n"
                response += f"📊 Engagement Score: {analysis_result['engagement_score']:.1%}\\n"
                response += f"🛡️ Safety Score: {analysis_result['safety_score']:.1%}\\n\\n"
                
                if analysis_result['safety_score'] > 0.7:
                    response += "✅ Safe to share with most friends\\n"
                else:
                    response += "⚠️ Consider your audience before sharing\\n"
                
                response += f"\\n🔗 URL: {url}"
                
                return response
                
            except Exception as e:
                self.logger.error(f"Reel analysis failed: {e}")
                return f"❌ Failed to analyze reel: {str(e)}"
        
        else:
            return "Please provide a valid Instagram reel URL"
    
    async def _handle_humor_analysis(self, content: str) -> str:
        """Handle humor analysis for text content"""
        return await self.humor_mind.process_content(content, "telegram", "all")
    
    async def _handle_general_message(self, message: str) -> str:
        """Handle general messages"""
        if self.learning_mode:
            # Log message for learning
            self.humor_db.add_humor_vector(
                HumorVector(
                    content_id=f"msg_{datetime.now().timestamp()}",
                    humor_type="general",
                    cultural_context="conversation",
                    relationship_appropriateness=0.9,
                    social_impact_score=0.5,
                    engagement_metrics={'message': message},
                    timestamp=datetime.now()
                )
            )
            return f"📝 Logged for learning: '{message[:50]}...'"
        
        return f"Got it! Type /help for commands or share a reel for analysis."
    
    async def _handle_friends_command(self, parts: List[str]) -> str:
        """Handle friends management commands"""
        if len(parts) < 2:
            return "Usage: /friends <add/list/update> [details]"
        
        action = parts[1].lower()
        
        if action == 'list':
            # Get friends from database
            return "👥 **Your Friends**\\n\\n• Rahul (Close Friend)\\n• Mom (Family)\\n• Priya (Colleague)\\n\\nUse /friends add to add more friends"
        
        elif action == 'add':
            if len(parts) < 5:
                return "Usage: /friends add <name> <category> <humor_tolerance>\\nExample: /friends add John close_friend 0.8"
            
            name = parts[2]
            category = parts[3]
            tolerance = float(parts[4]) if parts[4].replace('.', '').isdigit() else 0.5
            
            self.humor_db.add_friend(
                friend_id=f"user_{name.lower()}",
                name=name,
                category=category,
                humor_tolerance=tolerance
            )
            
            return f"✅ Added {name} as {category} (humor tolerance: {tolerance})"
        
        else:
            return "Available actions: list, add"
    
    async def _handle_feedback_command(self, parts: List[str]) -> str:
        """Handle feedback logging"""
        if len(parts) < 4:
            return "Usage: /feedback <content_id> <friend_name> <reaction> [sentiment]\\nExample: /feedback reel_123 Rahul like 0.8"
        
        content_id = parts[1]
        friend_name = parts[2]
        reaction = parts[3]
        sentiment = float(parts[4]) if len(parts) > 4 and parts[4].replace('.', '').replace('-', '').isdigit() else 0.5
        
        self.humor_mind.log_interaction_feedback(
            content_id=content_id,
            friend_id=f"user_{friend_name.lower()}",
            reaction_type=reaction,
            sentiment=sentiment
        )
        
        return f"✅ Logged {reaction} from {friend_name} with sentiment {sentiment}"
    
    async def _get_humor_insights(self) -> str:
        """Get humor insights and recommendations"""
        insights = self.humor_db.get_daily_humor_insights()
        
        response = f"🧠 **HUMOR INSIGHTS**\\n\\n"
        response += f"📊 Today's Performance:\\n"
        response += f"• Interactions: {insights['total_interactions']}\\n"
        response += f"• Avg Sentiment: {insights['avg_sentiment']:.1%}\\n"
        response += f"• Effectiveness: {insights['avg_humor_effectiveness']:.1%}\\n\\n"
        
        if insights['best_humor_types']:
            response += "🏆 **Best Performing**:\\n"
            for humor_type, effectiveness, count in insights['best_humor_types'][:2]:
                response += f"• {humor_type.replace('_', ' ').title()}: {effectiveness:.1%}\\n"
            response += "\\n"
        
        response += "💡 **Recommendations**:\\n"
        if insights['avg_humor_effectiveness'] < 0.5:
            response += "• Try more observational humor\\n"
            response += "• Add cultural references\\n"
        else:
            response += "• Keep up the good work!\\n"
            response += "• Experiment with new humor types\\n"
        
        return response
    
    async def _get_user_stats(self) -> str:
        """Get user statistics"""
        # Simulate stats (in real implementation, query database)
        stats = {
            'total_analyzed': 42,
            'avg_safety_score': 0.75,
            'best_humor_type': 'observational',
            'friend_interactions': 15,
            'learning_points': 8
        }
        
        response = f"📈 **YOUR STATS**\\n\\n"
        response += f"🎭 Content Analyzed: {stats['total_analyzed']}\\n"
        response += f"🛡️ Avg Safety Score: {stats['avg_safety_score']:.1%}\\n"
        response += f"🏆 Best Humor Type: {stats['best_humor_type'].title()}\\n"
        response += f"👥 Friend Interactions: {stats['friend_interactions']}\\n"
        response += f"🧠 Learning Points: {stats['learning_points']}\\n\\n"
        response += "Keep creating great content! 🚀"
        
        return response
    
    def _get_help_text(self) -> str:
        """Get help text with all available commands"""
        help_text = """
🤖 **Enhanced BhoolaBot Commands**

**Content Analysis:**
/analyze <text> - Analyze humor in text
/report - Get daily humor report
/insights - Get humor insights & tips

**Social Features:**
/friends list - Show your friends
/friends add <name> <category> <tolerance> - Add friend
/feedback <content_id> <friend> <reaction> [sentiment] - Log feedback

**Settings:**
/learning - Toggle learning mode
/stats - Show your statistics

**Other:**
/help - Show this help

**Direct Features:**
• Send Instagram reel URL for analysis
• Send any text for humor analysis
• Bot learns from your interactions!

Example: "Just had the worst coffee ever! ☕😅"
        """.strip()
        
        return help_text

class BhoolaScheduler:
    """Scheduler for daily reports and reminders"""
    
    def __init__(self, bot: EnhancedBhoolaBot):
        self.bot = bot
        self.logger = logging.getLogger(__name__)
    
    async def start_scheduler(self):
        """Start background scheduler tasks"""
        self.logger.info("Starting scheduler...")
        
        # Schedule daily report at 11 PM
        await self._schedule_daily_report()
        
        # Schedule weekly insights on Sundays
        await self._schedule_weekly_insights()
    
    async def _schedule_daily_report(self):
        """Send daily report at 11 PM"""
        while True:
            now = datetime.now()
            
            # Check if it's 11 PM
            if now.hour == 23 and now.minute == 0:
                report = await self.bot.humor_mind.get_daily_insights()
                self.logger.info("Daily report generated")
                print(f"\\n📊 DAILY REPORT:\\n{report}")
                
                # Wait 61 seconds to avoid duplicate reports
                await asyncio.sleep(61)
            
            # Check every minute
            await asyncio.sleep(60)
    
    async def _schedule_weekly_insights(self):
        """Send weekly insights on Sundays"""
        while True:
            now = datetime.now()
            
            # Check if it's Sunday at 10 AM
            if now.weekday() == 6 and now.hour == 10 and now.minute == 0:
                insights = await self._generate_weekly_insights()
                self.logger.info("Weekly insights generated")
                print(f"\\n📅 WEEKLY INSIGHTS:\\n{insights}")
                
                # Wait an hour to avoid duplicates
                await asyncio.sleep(3600)
            
            # Check every 10 minutes
            await asyncio.sleep(600)
    
    async def _generate_weekly_insights(self) -> str:
        """Generate weekly humor insights"""
        # Get data for the past week
        end_date = datetime.now()
        start_date = end_date - timedelta(days=7)
        
        # Simulate weekly analysis
        weekly_stats = {
            'total_content': 25,
            'avg_effectiveness': 0.68,
            'best_day': 'Wednesday',
            'improvement_areas': ['timing', 'cultural_context'],
            'trending_humor': 'observational'
        }
        
        report = f"📅 **WEEKLY HUMOR INSIGHTS**\\n\\n"
        report += f"📊 Content Created: {weekly_stats['total_content']}\\n"
        report += f"🎯 Avg Effectiveness: {weekly_stats['avg_effectiveness']:.1%}\\n"
        report += f"🌟 Best Day: {weekly_stats['best_day']}\\n"
        report += f"📈 Trending: {weekly_stats['trending_humor'].title()} humor\\n\\n"
        
        report += "💡 **Focus Areas for Next Week:**\\n"
        for area in weekly_stats['improvement_areas']:
            report += f"• {area.replace('_', ' ').title()}\\n"
        
        report += "\\n🚀 Keep experimenting and learning!"
        
        return report

# Main application entry point
async def main():
    """Main entry point for enhanced BhoolaBot"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    print("🚀 Starting Enhanced BhoolaBot...")
    
    # Initialize bot
    bot = EnhancedBhoolaBot()
    
    # Initialize scheduler
    scheduler = BhoolaScheduler(bot)
    
    # Start bot and scheduler concurrently
    await asyncio.gather(
        bot.start_bot(),
        scheduler.start_scheduler()
    )

if __name__ == "__main__":
    asyncio.run(main())
