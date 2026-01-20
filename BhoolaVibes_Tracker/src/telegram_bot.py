"""
Telegram Bot Handler for BhoolaVibes Tracker
Handles incoming reels, user interactions, and feedback collection
"""

import asyncio
import logging
import os
from datetime import datetime
from typing import Optional
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, MessageHandler, CallbackQueryHandler,
    ContextTypes, filters
)

logger = logging.getLogger(__name__)

class BhoolaVibesBot:
    """Main Telegram bot class for handling reel forwarding and analysis"""
    
    def __init__(self, config_manager, data_manager, insight_engine):
        self.config = config_manager
        self.data_manager = data_manager
        self.insight_engine = insight_engine
        self.app = None
        
    async def start_polling(self):
        """Start the bot polling for messages"""
        if not self.config.get_telegram_token():
            raise ValueError("Telegram bot token not found! Set TELEGRAM_BOT_TOKEN environment variable")
        
        # Create the Application
        self.app = Application.builder().token(self.config.get_telegram_token()).build()
        
        # Add handlers
        self.app.add_handler(CommandHandler("start", self.start_command))
        self.app.add_handler(CommandHandler("help", self.help_command))
        self.app.add_handler(CommandHandler("stats", self.stats_command))
        self.app.add_handler(CommandHandler("insights", self.insights_command))
        self.app.add_handler(CommandHandler("status", self.status_command))
        self.app.add_handler(MessageHandler(filters.VIDEO, self.handle_video))
        self.app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_text))
        self.app.add_handler(CallbackQueryHandler(self.handle_rating))
        
        # Start polling
        await self.app.run_polling(allowed_updates=Update.ALL_TYPES)
    
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /start command"""
        welcome_text = """
🔥 **BhoolaVibes Tracker is ready!**

Forward me Instagram reels and I'll learn your creative DNA!

**How to use:**
1. Forward a reel to me
2. Rate it when prompted (1-5 stars)
3. Add tags like #funny #relatable #cringe
4. Get daily insights about your preferences

**Commands:**
/help - Show this help
/stats - View your stats
/insights - Get current insights

Let's start tracking your vibes! 🚀
        """
        await update.message.reply_text(welcome_text, parse_mode='Markdown')
    
    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /help command"""
        help_text = """
🤖 **BhoolaVibes Tracker Help**

**Commands:**
• `/start` - Initialize the bot
• `/help` - Show this help message
• `/stats` - View your tracking statistics
• `/insights` - Get AI insights about your preferences

**How to track reels:**
1. Go to Instagram and find a reel you want to analyze
2. Tap the share button → Copy Link or Forward to Telegram
3. Send the link or forward the video to this bot
4. Rate the reel (1-5 stars) when prompted
5. Add optional tags like #funny #deep #cringe

**Tags you can use:**
#funny #deep #motivational #cringe #relatable #art #music #dance #tech #food #travel #fashion #meme #educational #emotional

The AI learns from your ratings and tags to understand your creative preferences!
        """
        await update.message.reply_text(help_text, parse_mode='Markdown')
    
    async def stats_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /stats command"""
        user_id = update.effective_user.id
        stats = await self.data_manager.get_user_stats(user_id)
        
        stats_text = f"""
📊 **Your BhoolaVibes Stats**

🎬 **Total Reels**: {stats.get('total_reels', 0)}
⭐ **Average Rating**: {stats.get('avg_rating', 0):.1f}/5
🔥 **Top Tags**: {', '.join(stats.get('top_tags', ['None yet'])[:5])}
📅 **Days Active**: {stats.get('days_active', 0)}
📈 **This Week**: {stats.get('this_week', 0)} reels

**Most Recent Activity:**
{stats.get('recent_activity', 'No recent activity')}
        """
        await update.message.reply_text(stats_text, parse_mode='Markdown')
    
    async def insights_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /insights command"""
        user_id = update.effective_user.id
        insights = await self.insight_engine.generate_insights(user_id)
        
        if insights:
            await update.message.reply_text(insights, parse_mode='Markdown')
        else:
            await update.message.reply_text(
                "🤔 Not enough data for insights yet. Forward more reels and rate them!"
            )
    
    async def status_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /status command - show analyzer status"""
        if hasattr(self.data_manager, 'analyzer_manager') and self.data_manager.analyzer_manager:
            analyzer_status = self.data_manager.analyzer_manager.get_analyzer_status()
            
            status_text = "🔍 **Analyzer Status:**\n\n"
            for name, status in analyzer_status.items():
                status_icon = "✅" if status['available'] else "❌"
                enabled_icon = "🟢" if status['enabled'] else "🔴"
                status_text += f"{status_icon} {enabled_icon} **{name}**\n"
                
                if not status['available'] and status['requirements']:
                    status_text += f"   Missing: {', '.join(status['requirements'])}\n"
                
                status_text += "\n"
            
            status_text += "🟢 = Enabled | 🔴 = Disabled\n"
            status_text += "✅ = Available | ❌ = Missing dependencies"
            
            await update.message.reply_text(status_text, parse_mode='Markdown')
        else:
            await update.message.reply_text("❌ Analyzer manager not available")
    
    async def handle_video(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle incoming video/reel"""
        try:
            video = update.message.video
            user_id = update.effective_user.id
            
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
            
            # Store the video for processing
            await self.data_manager.store_reel(user_id, video, update.message)
            
            await update.message.reply_text(
                "🎬 Reel received! How would you rate this?\n\n"
                "After rating, you can add tags like: #funny #deep #cringe",
                reply_markup=reply_markup
            )
            
        except Exception as e:
            logger.error(f"Error handling video: {e}")
            await update.message.reply_text("❌ Error processing video. Please try again.")
    
    async def handle_rating(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle rating button clicks"""
        try:
            query = update.callback_query
            await query.answer()
            
            # Parse callback data
            parts = query.data.split('_')
            if len(parts) >= 3 and parts[0] == "rate":
                rating = int(parts[1])
                video_id = '_'.join(parts[2:])
                user_id = query.from_user.id
                
                # Store the rating
                await self.data_manager.store_rating(user_id, video_id, rating)
                
                # Update message
                rating_stars = "⭐" * rating
                await query.edit_message_text(
                    f"✅ Rated: {rating_stars} ({rating}/5)\n\n"
                    f"💡 You can now add tags by replying with hashtags like:\n"
                    f"#funny #relatable #deep #cringe #motivational"
                )
                
                # Trigger analysis
                await self.data_manager.analyze_reel(user_id, video_id)
                
        except Exception as e:
            logger.error(f"Error handling rating: {e}")
            await query.message.reply_text("❌ Error saving rating. Please try again.")
    
    async def handle_text(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle text messages (for tags and other input)"""
        try:
            text = update.message.text.strip()
            user_id = update.effective_user.id
            
            # Check if this is a hashtag message
            if '#' in text:
                # Extract hashtags
                words = text.split()
                tags = [word for word in words if word.startswith('#')]
                
                if tags:
                    # For now, we'll assume this is for the most recent untagged reel
                    # In a more sophisticated version, we'd track which reel is being tagged
                    
                    await update.message.reply_text(
                        f"🏷️ Tags received: {' '.join(tags)}\n\n"
                        f"💡 Currently tags are stored but not linked to specific reels.\n"
                        f"In the next update, rate a reel and then send tags to link them!"
                    )
                    
                    # TODO: Implement tag linking to specific reels
                    return
            
            # Handle other text input
            if text.lower() in ['hi', 'hello', 'hey']:
                await update.message.reply_text(
                    "👋 Hey! Forward me some Instagram reels to start learning your preferences!"
                )
            elif 'help' in text.lower():
                await self.help_command(update, context)
            else:
                await update.message.reply_text(
                    "🤔 I don't understand that yet. Try:\n"
                    "• Forward an Instagram reel\n"
                    "• Use /help for commands\n"
                    "• Send hashtags like #funny #deep after rating"
                )
                
        except Exception as e:
            logger.error(f"Error handling text: {e}")
            await update.message.reply_text("❌ Error processing message.")
