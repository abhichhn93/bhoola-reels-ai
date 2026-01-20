"""
Enhanced BhoolaVibes Bot - Integration with Existing Bot
Extends the current bot with advanced reel analysis capabilities
"""

import asyncio
import logging
import os
import json
import csv
from datetime import datetime
from typing import Optional, List
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, MessageHandler, CallbackQueryHandler,
    ContextTypes, filters
)

# Import our enhanced modules
try:
    import sys
    sys.path.append('/Users/abhichauhan/Desktop/BhoolaReelsAI/BhoolaVibes_Tracker')
    from src.config_manager import ConfigManager
    from src.data_manager import DataManager
    from src.insight_engine import InsightEngine
    from analyzers.analyzer_manager import AnalyzerManager
except ImportError as e:
    print(f"⚠️ Enhanced modules not available: {e}")
    print("Running in basic mode...")

logger = logging.getLogger(__name__)

class EnhancedBhoolaBot:
    """Enhanced version of your existing bot with BhoolaVibes Tracker capabilities"""
    
    def __init__(self, bot_token: str):
        self.bot_token = bot_token
        self.app = None
        
        # Legacy storage paths (maintaining compatibility)
        self.data_log = "/Users/abhichauhan/Desktop/BhoolaReelsAI/storage/reel_logs.csv"
        self.contacts_file = "/Users/abhichauhan/Desktop/BhoolaReelsAI/storage/contact_profiles.json"
        
        # Enhanced components (if available)
        try:
            self.config = ConfigManager()
            self.data_manager = DataManager()
            self.analyzer_manager = AnalyzerManager(self.config)
            self.data_manager.analyzer_manager = self.analyzer_manager
            self.insight_engine = InsightEngine(self.data_manager)
            self.enhanced_mode = True
            logger.info("🚀 Enhanced mode enabled!")
        except Exception as e:
            logger.warning(f"⚠️ Enhanced mode unavailable: {e}")
            self.enhanced_mode = False
        
        # Ensure storage exists
        os.makedirs(os.path.dirname(self.data_log), exist_ok=True)
        os.makedirs(os.path.dirname(self.contacts_file), exist_ok=True)
    
    async def start_bot(self):
        """Start the enhanced bot"""
        self.app = Application.builder().token(self.bot_token).build()
        
        # Original commands (maintaining compatibility)
        self.app.add_handler(CommandHandler("start", self.start_command))
        self.app.add_handler(CommandHandler("help", self.help_command))
        self.app.add_handler(CommandHandler("t", self.tag_command))
        self.app.add_handler(CommandHandler("r", self.rate_command))
        self.app.add_handler(CommandHandler("rel", self.relation_command))
        
        # Enhanced commands (new features)
        if self.enhanced_mode:
            self.app.add_handler(CommandHandler("stats", self.stats_command))
            self.app.add_handler(CommandHandler("insights", self.insights_command))
            self.app.add_handler(CommandHandler("status", self.status_command))
            self.app.add_handler(CommandHandler("vibes", self.vibes_command))
            self.app.add_handler(MessageHandler(filters.VIDEO, self.handle_video))
            self.app.add_handler(CallbackQueryHandler(self.handle_rating_callback))
        
        # Text message handler
        self.app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_text))
        
        logger.info("🔥 Enhanced BhoolaBot is starting...")
        await self.app.run_polling()
    
    # === ORIGINAL COMMANDS (ENHANCED) ===
    
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Enhanced /start command"""
        welcome_text = """🔥 **Enhanced BhoolaBot is Ready!**

🎯 **Original Features:**
• `/t <tags>` - Add tags
• `/r <rating>` - Rate content (1-5)
• `/rel <name> <type>` - Set relationships

"""
        
        if self.enhanced_mode:
            welcome_text += """🚀 **NEW: BhoolaVibes Tracker Features:**
• Forward Instagram reels for AI analysis
• `/stats` - View your consumption stats
• `/insights` - Get AI insights about your preferences
• `/vibes` - Get today's vibe summary
• `/status` - Check analyzer status

**🎬 How to use:** Forward reels → Rate them → Get insights!
"""
        else:
            welcome_text += """⚠️ **Basic Mode:** Enhanced features unavailable.
Run setup in BhoolaVibes_Tracker for full features.
"""
        
        await update.message.reply_text(welcome_text, parse_mode='Markdown')
    
    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Enhanced help command"""
        help_text = """📌 **BhoolaBot Commands:**

**🏷️ Tagging & Rating:**
• `/t funny relatable` - Add tags to content
• `/r 4` - Rate content (1-5 stars)
• `/rel John friend` - Set relationship type

**📋 Lists:**
• `/list_tags` - See all your tags
• `/list_rels` - See all relationships

"""
        
        if self.enhanced_mode:
            help_text += """**🧠 AI Insights:**
• `/stats` - Your consumption statistics
• `/insights` - AI analysis of your preferences
• `/vibes` - Today's mood and content summary
• `/status` - Check what analyzers are running

**🎬 Reel Analysis:**
1. Forward Instagram reel to this chat
2. Rate it when prompted (1-5 stars)
3. Add tags using the rating interface
4. Get daily insights about your preferences!
"""
        
        await update.message.reply_text(help_text, parse_mode='Markdown')
    
    async def tag_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Enhanced /t command for tagging"""
        args = context.args
        if not args:
            await update.message.reply_text("⚠️ Usage: `/t tag1 tag2 tag3`")
            return
        
        tags = [tag.strip() for tag in args]
        user_id = update.effective_user.id
        timestamp = datetime.now()
        
        # Store in legacy format
        self._log_to_csv({
            'timestamp': timestamp.isoformat(),
            'user_id': user_id,
            'action': 'tag',
            'content': ', '.join(tags),
            'message_id': update.message.message_id
        })
        
        await update.message.reply_text(f"✅ **Tags added:** {', '.join(tags)}")
        
        # If enhanced mode and previous message was a video, associate tags
        if self.enhanced_mode and update.message.reply_to_message:
            if update.message.reply_to_message.video:
                # Associate tags with the video
                video_id = update.message.reply_to_message.video.file_id
                await self.data_manager.store_tags(user_id, video_id, tags)
                await update.message.reply_text("🎬 Tags linked to the reel!")
    
    async def rate_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Enhanced /r command for rating"""
        if not context.args:
            await update.message.reply_text("⚠️ Usage: `/r 4` (rating 1-5)")
            return
        
        try:
            rating = int(context.args[0])
            if rating < 1 or rating > 5:
                raise ValueError()
        except ValueError:
            await update.message.reply_text("⚠️ Rating must be 1-5")
            return
        
        user_id = update.effective_user.id
        timestamp = datetime.now()
        
        # Store in legacy format
        self._log_to_csv({
            'timestamp': timestamp.isoformat(),
            'user_id': user_id,
            'action': 'rating',
            'content': str(rating),
            'message_id': update.message.message_id
        })
        
        stars = "⭐" * rating
        await update.message.reply_text(f"🌟 **Rating saved:** {stars} ({rating}/5)")
        
        # If enhanced mode and replying to video, store enhanced rating
        if self.enhanced_mode and update.message.reply_to_message:
            if update.message.reply_to_message.video:
                video_id = update.message.reply_to_message.video.file_id
                await self.data_manager.store_rating(user_id, video_id, rating)
                await update.message.reply_text("🎬 Rating linked to the reel!")
    
    async def relation_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Enhanced /rel command for relationships"""
        args = context.args
        if len(args) < 2:
            await update.message.reply_text("⚠️ Usage: `/rel John friend`")
            return
        
        name, relation = args[0], args[1]
        user_id = update.effective_user.id
        
        # Store in legacy contacts file
        self._store_contact(user_id, name, relation)
        
        await update.message.reply_text(f"👥 **Relationship set:** {name} → {relation}")
    
    # === NEW ENHANCED COMMANDS ===
    
    async def stats_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show user statistics"""
        if not self.enhanced_mode:
            await update.message.reply_text("⚠️ Enhanced features unavailable. Please run setup.")
            return
        
        user_id = update.effective_user.id
        stats = await self.data_manager.get_user_stats(user_id)
        
        # Combine with legacy data
        legacy_stats = self._get_legacy_stats(user_id)
        
        stats_text = f"""📊 **Your BhoolaVibes Stats**

🎬 **Reels Analysis:**
• Total reels: {stats.get('total_reels', 0)}
• Average rating: {stats.get('avg_rating', 0):.1f}/5
• This week: {stats.get('this_week', 0)} reels

🏷️ **Legacy Data:**
• Total tags: {legacy_stats.get('total_tags', 0)}
• Total ratings: {legacy_stats.get('total_ratings', 0)}
• Days active: {stats.get('days_active', legacy_stats.get('days_active', 0))}

🔥 **Top Tags:** {', '.join(stats.get('top_tags', ['None yet'])[:5])}

**Recent Activity:**
{stats.get('recent_activity', 'No recent activity')}
        """
        await update.message.reply_text(stats_text, parse_mode='Markdown')
    
    async def insights_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Get AI insights"""
        if not self.enhanced_mode:
            await update.message.reply_text("⚠️ Enhanced features unavailable. Please run setup.")
            return
        
        user_id = update.effective_user.id
        insights = await self.insight_engine.generate_insights(user_id)
        
        if insights:
            await update.message.reply_text(insights, parse_mode='Markdown')
        else:
            await update.message.reply_text(
                "🤔 Not enough data for AI insights yet.\n\n"
                "Forward more reels and rate them to unlock insights!"
            )
    
    async def vibes_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Get today's vibe summary"""
        if not self.enhanced_mode:
            await update.message.reply_text("⚠️ Enhanced features unavailable. Please run setup.")
            return
        
        user_id = update.effective_user.id
        summary = await self.insight_engine.generate_daily_summary(user_id)
        
        if summary:
            await update.message.reply_text(summary, parse_mode='Markdown')
        else:
            await update.message.reply_text(
                "📱 No reels tracked today yet.\n\n"
                "Forward some reels and rate them to get your daily vibes!"
            )
    
    async def status_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show system status"""
        if not self.enhanced_mode:
            await update.message.reply_text(
                "⚠️ **Basic Mode Active**\n\n"
                "Enhanced BhoolaVibes features unavailable.\n"
                "Run setup in BhoolaVibes_Tracker folder for full features."
            )
            return
        
        analyzer_status = self.analyzer_manager.get_analyzer_status()
        
        status_text = "🔍 **System Status:**\n\n"
        for name, status in analyzer_status.items():
            status_icon = "✅" if status['available'] else "❌"
            enabled_icon = "🟢" if status['enabled'] else "🔴"
            status_text += f"{status_icon} {enabled_icon} **{name}**\n"
            
            if not status['available'] and status['requirements']:
                status_text += f"   Missing: {', '.join(status['requirements'])}\n"
            
            status_text += "\n"
        
        status_text += "\n🟢 = Enabled | 🔴 = Disabled\n"
        status_text += "✅ = Available | ❌ = Missing dependencies"
        
        await update.message.reply_text(status_text, parse_mode='Markdown')
    
    # === VIDEO HANDLING ===
    
    async def handle_video(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle incoming videos with enhanced analysis"""
        if not self.enhanced_mode:
            await self.handle_video_basic(update, context)
            return
        
        try:
            video = update.message.video
            user_id = update.effective_user.id
            
            # Store in enhanced system
            reel_id = await self.data_manager.store_reel(user_id, video, update.message)
            
            # Create rating keyboard
            keyboard = [
                [
                    InlineKeyboardButton("⭐", callback_data=f"rate_1_{video.file_id}"),
                    InlineKeyboardButton("⭐⭐", callback_data=f"rate_2_{video.file_id}"),
                    InlineKeyboardButton("⭐⭐⭐", callback_data=f"rate_3_{video.file_id}"),
                    InlineKeyboardButton("⭐⭐⭐⭐", callback_data=f"rate_4_{video.file_id}"),
                    InlineKeyboardButton("⭐⭐⭐⭐⭐", callback_data=f"rate_5_{video.file_id}")
                ]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await update.message.reply_text(
                "🎬 **Reel received!** How would you rate this?\n\n"
                "After rating, you can add tags like: #funny #deep #cringe\n"
                "Or use: `/t funny relatable` to add tags",
                reply_markup=reply_markup
            )
            
        except Exception as e:
            logger.error(f"Error handling video: {e}")
            await update.message.reply_text("❌ Error processing video. Please try again.")
    
    async def handle_video_basic(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Basic video handling without enhanced features"""
        await update.message.reply_text(
            "🎬 Video received!\n\n"
            "Use: `/r 4` to rate it (1-5)\n"
            "Use: `/t funny relatable` to add tags\n\n"
            "💡 Setup BhoolaVibes_Tracker for AI analysis!"
        )
    
    async def handle_rating_callback(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle rating button clicks"""
        query = update.callback_query
        await query.answer()
        
        parts = query.data.split('_')
        if len(parts) >= 3 and parts[0] == "rate":
            rating = int(parts[1])
            video_id = '_'.join(parts[2:])
            user_id = query.from_user.id
            
            # Store in enhanced system
            await self.data_manager.store_rating(user_id, video_id, rating)
            
            # Also log in legacy format
            self._log_to_csv({
                'timestamp': datetime.now().isoformat(),
                'user_id': user_id,
                'action': 'rating',
                'content': str(rating),
                'video_id': video_id
            })
            
            rating_stars = "⭐" * rating
            await query.edit_message_text(
                f"✅ **Rated:** {rating_stars} ({rating}/5)\n\n"
                f"💡 Add tags with: `/t funny relatable deep`\n"
                f"🧠 Check `/insights` for AI analysis!"
            )
            
            # Trigger analysis
            await self.data_manager.analyze_reel(user_id, video_id)
    
    async def handle_text(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle text messages"""
        text = update.message.text.lower()
        
        # Check for hashtags (alternative to /t command)
        if '#' in text:
            hashtags = [word[1:] for word in text.split() if word.startswith('#')]
            if hashtags:
                user_id = update.effective_user.id
                
                # Store tags
                self._log_to_csv({
                    'timestamp': datetime.now().isoformat(),
                    'user_id': user_id,
                    'action': 'hashtag',
                    'content': ', '.join(hashtags),
                    'message_id': update.message.message_id
                })
                
                await update.message.reply_text(f"🏷️ **Hashtags detected:** {', '.join(['#' + tag for tag in hashtags])}")
                
                # If enhanced mode and replying to video
                if (self.enhanced_mode and update.message.reply_to_message and 
                    update.message.reply_to_message.video):
                    video_id = update.message.reply_to_message.video.file_id
                    await self.data_manager.store_tags(user_id, video_id, hashtags)
                    await update.message.reply_text("🎬 Tags linked to reel!")
        else:
            # General response
            await update.message.reply_text(
                "👋 Hey! Use `/help` to see available commands.\n\n"
                "💡 Forward Instagram reels for AI analysis!"
            )
    
    # === LEGACY DATA METHODS ===
    
    def _log_to_csv(self, data):
        """Log data to legacy CSV format"""
        try:
            file_exists = os.path.exists(self.data_log)
            with open(self.data_log, 'a', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=['timestamp', 'user_id', 'action', 'content', 'message_id', 'video_id'])
                if not file_exists:
                    writer.writeheader()
                writer.writerow(data)
        except Exception as e:
            logger.error(f"Error logging to CSV: {e}")
    
    def _store_contact(self, user_id, name, relation):
        """Store contact in legacy format"""
        try:
            contacts = {}
            if os.path.exists(self.contacts_file):
                with open(self.contacts_file, 'r', encoding='utf-8') as f:
                    contacts = json.load(f)
            
            if str(user_id) not in contacts:
                contacts[str(user_id)] = {}
            
            contacts[str(user_id)][name] = {
                'relation': relation,
                'timestamp': datetime.now().isoformat()
            }
            
            with open(self.contacts_file, 'w', encoding='utf-8') as f:
                json.dump(contacts, f, indent=2, ensure_ascii=False)
                
        except Exception as e:
            logger.error(f"Error storing contact: {e}")
    
    def _get_legacy_stats(self, user_id):
        """Get statistics from legacy data"""
        stats = {'total_tags': 0, 'total_ratings': 0, 'days_active': 0}
        
        try:
            if os.path.exists(self.data_log):
                with open(self.data_log, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    dates = set()
                    for row in reader:
                        if row['user_id'] == str(user_id):
                            if row['action'] in ['tag', 'hashtag']:
                                stats['total_tags'] += 1
                            elif row['action'] == 'rating':
                                stats['total_ratings'] += 1
                            
                            # Track unique dates
                            try:
                                date = datetime.fromisoformat(row['timestamp']).date()
                                dates.add(date)
                            except:
                                pass
                    
                    stats['days_active'] = len(dates)
        except Exception as e:
            logger.error(f"Error getting legacy stats: {e}")
        
        return stats

# === MAIN EXECUTION ===

async def main():
    """Main function to run the enhanced bot"""
    # Use your existing bot token
    BOT_TOKEN = "7956759525:AAHKAIhAvftbVTEFaS4L954JjM-YHUwWvi0"
    
    # Setup logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    bot = EnhancedBhoolaBot(BOT_TOKEN)
    await bot.start_bot()

if __name__ == "__main__":
    asyncio.run(main())
