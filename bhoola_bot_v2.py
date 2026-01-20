"""
BhoolaBot v2 - Enhanced version of your existing bot
Simple extension that adds reel watching capabilities
"""
import os
import json
import csv
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters, CallbackQueryHandler

# Your existing bot token
BOT_TOKEN = "7956759525:AAHKAIhAvftbVTEFaS4L954JjM-YHUwWvi0"

# Storage paths (same as your original bot)
STORAGE_DIR = "/Users/abhichauhan/Desktop/BhoolaReelsAI/storage"
DATA_LOG = f"{STORAGE_DIR}/reel_logs.csv"
CONTACTS_FILE = f"{STORAGE_DIR}/contact_profiles.json"

# Ensure storage exists
os.makedirs(STORAGE_DIR, exist_ok=True)

def log_to_csv(data):
    """Log data to CSV (same format as original)"""
    file_exists = os.path.exists(DATA_LOG)
    with open(DATA_LOG, 'a', newline='', encoding='utf-8') as f:
        fieldnames = ['timestamp', 'user_id', 'action', 'content', 'message_id', 'video_id', 'extra_data']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow(data)

def get_user_stats(user_id):
    """Get user stats from CSV data"""
    stats = {'total_entries': 0, 'tags': 0, 'ratings': 0, 'videos': 0, 'avg_rating': 0}
    
    if not os.path.exists(DATA_LOG):
        return stats
    
    ratings = []
    with open(DATA_LOG, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['user_id'] == str(user_id):
                stats['total_entries'] += 1
                if row['action'] == 'tag':
                    stats['tags'] += 1
                elif row['action'] == 'rating':
                    stats['ratings'] += 1
                    try:
                        ratings.append(int(row['content']))
                    except:
                        pass
                elif row['action'] == 'video_received':
                    stats['videos'] += 1
    
    if ratings:
        stats['avg_rating'] = sum(ratings) / len(ratings)
    
    return stats

# === ENHANCED COMMANDS ===

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Enhanced start command"""
    welcome_text = """🔥 **BhoolaBot v2 is Ready!**

🎯 **Your Familiar Commands:**
• `/t funny relatable` - Add tags
• `/r 4` - Rate content (1-5)  
• `/rel John friend` - Set relationships

🚀 **NEW: Reel Watching Features:**
• Forward Instagram reels for tracking
• Get smart rating buttons
• `/stats` - View your watching patterns
• `/insights` - Get simple insights

**🎬 How to use:** Forward reels → Rate them → Get insights!
    """
    await update.message.reply_text(welcome_text, parse_mode='Markdown')

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Enhanced help command"""
    help_text = """📌 **BhoolaBot v2 Commands:**

**🏷️ Original Commands:**
• `/t funny relatable` - Add tags to content
• `/r 4` - Rate content (1-5 stars)
• `/rel John friend` - Set relationship type

**📊 New Features:**
• `/stats` - Your watching statistics
• `/insights` - Simple insights about your preferences

**🎬 Reel Watching:**
1. Forward Instagram reel to this chat
2. Click the rating buttons (⭐⭐⭐⭐⭐)
3. Use `/t` to add tags
4. Check `/stats` to see patterns

**💡 Example workflow:**
[Forward reel] → [Click ⭐⭐⭐⭐] → `/t funny relatable` → `/stats`
    """
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def t_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Enhanced tag command"""
    args = context.args
    if not args:
        await update.message.reply_text("⚠️ Usage: `/t funny relatable deep`")
        return
    
    tags = [tag.strip() for tag in args]
    user_id = update.effective_user.id
    timestamp = datetime.now()
    
    # Log the tags
    log_to_csv({
        'timestamp': timestamp.isoformat(),
        'user_id': user_id,
        'action': 'tag',
        'content': ', '.join(tags),
        'message_id': update.message.message_id,
        'video_id': '',
        'extra_data': f"reply_to: {update.message.reply_to_message.message_id if update.message.reply_to_message else 'none'}"
    })
    
    await update.message.reply_text(f"✅ **Tags added:** {', '.join(tags)}")

async def r_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Enhanced rating command"""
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
    
    # Log the rating
    log_to_csv({
        'timestamp': timestamp.isoformat(),
        'user_id': user_id,
        'action': 'rating',
        'content': str(rating),
        'message_id': update.message.message_id,
        'video_id': '',
        'extra_data': f"reply_to: {update.message.reply_to_message.message_id if update.message.reply_to_message else 'none'}"
    })
    
    stars = "⭐" * rating
    await update.message.reply_text(f"🌟 **Rating saved:** {stars} ({rating}/5)")

async def rel_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Enhanced relation command"""
    args = context.args
    if len(args) < 2:
        await update.message.reply_text("⚠️ Usage: `/rel John friend`")
        return
    
    name, relation = args[0], args[1]
    user_id = update.effective_user.id
    
    # Store in contacts file (same as original)
    contacts = {}
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, 'r', encoding='utf-8') as f:
            contacts = json.load(f)
    
    if str(user_id) not in contacts:
        contacts[str(user_id)] = {}
    
    contacts[str(user_id)][name] = {
        'relation': relation,
        'timestamp': datetime.now().isoformat()
    }
    
    with open(CONTACTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(contacts, f, indent=2, ensure_ascii=False)
    
    await update.message.reply_text(f"👥 **Relationship set:** {name} → {relation}")

async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """NEW: Show user statistics"""
    user_id = update.effective_user.id
    stats = get_user_stats(user_id)
    
    stats_text = f"""📊 **Your BhoolaBot v2 Stats**

📝 **Activity:**
• Total entries: {stats['total_entries']}
• Tags added: {stats['tags']}
• Ratings given: {stats['ratings']}
• Videos tracked: {stats['videos']}

⭐ **Rating Pattern:**
• Average rating: {stats['avg_rating']:.1f}/5

💡 **Quick insights:**
"""
    
    if stats['avg_rating'] > 4:
        stats_text += "• You have high standards! Most content you rate highly\n"
    elif stats['avg_rating'] > 3:
        stats_text += "• You're balanced - you rate content thoughtfully\n"
    elif stats['avg_rating'] > 0:
        stats_text += "• You're selective - you save ratings for content that matters\n"
    
    if stats['videos'] > stats['ratings']:
        stats_text += f"• You've tracked {stats['videos']} videos but rated {stats['ratings']} - try rating more for better insights!"
    
    await update.message.reply_text(stats_text, parse_mode='Markdown')

async def insights_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """NEW: Simple insights"""
    user_id = update.effective_user.id
    stats = get_user_stats(user_id)
    
    if stats['total_entries'] < 3:
        await update.message.reply_text(
            "🤔 **Not enough data for insights yet.**\n\n"
            "Try this:\n"
            "1. Forward some reels\n"
            "2. Rate them with `/r 4`\n"
            "3. Add tags with `/t funny relatable`\n"
            "4. Check back for insights!"
        )
        return
    
    insights_text = f"""🧠 **Your Simple Insights**

📈 **Your Pattern:**
• You've been active with {stats['total_entries']} actions
• Average rating: {stats['avg_rating']:.1f}/5

💡 **Observations:**
"""
    
    if stats['tags'] > stats['ratings']:
        insights_text += "• You're good at tagging! You describe content well\n"
    
    if stats['ratings'] > 0:
        if stats['avg_rating'] >= 4:
            insights_text += "• You seem to save content you really like\n"
        elif stats['avg_rating'] >= 3:
            insights_text += "• You have balanced taste in content\n"
        
    insights_text += "\n🎯 **Suggestions:**\n"
    insights_text += "• Keep rating content to build better insights\n"
    insights_text += "• Use descriptive tags like #funny #deep #relatable\n"
    insights_text += "• Forward more reels to see patterns emerge\n"
    
    await update.message.reply_text(insights_text, parse_mode='Markdown')

async def handle_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """NEW: Handle video messages with smart rating"""
    video = update.message.video
    user_id = update.effective_user.id
    timestamp = datetime.now()
    
    # Log video received
    log_to_csv({
        'timestamp': timestamp.isoformat(),
        'user_id': user_id,
        'action': 'video_received',
        'content': f"duration: {video.duration if video.duration else 'unknown'}s",
        'message_id': update.message.message_id,
        'video_id': video.file_id,
        'extra_data': f"size: {video.file_size if video.file_size else 'unknown'}"
    })
    
    # Create smart rating buttons
    keyboard = [
        [
            InlineKeyboardButton("⭐", callback_data=f"rate_1_{update.message.message_id}"),
            InlineKeyboardButton("⭐⭐", callback_data=f"rate_2_{update.message.message_id}"),
            InlineKeyboardButton("⭐⭐⭐", callback_data=f"rate_3_{update.message.message_id}"),
            InlineKeyboardButton("⭐⭐⭐⭐", callback_data=f"rate_4_{update.message.message_id}"),
            InlineKeyboardButton("⭐⭐⭐⭐⭐", callback_data=f"rate_5_{update.message.message_id}")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "🎬 **Reel tracked!** How would you rate this?\n\n"
        "After rating, add tags with: `/t funny relatable deep`\n"
        "Check your patterns with: `/stats`",
        reply_markup=reply_markup
    )

async def handle_rating_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle rating button clicks"""
    query = update.callback_query
    await query.answer()
    
    # Parse the callback data
    parts = query.data.split('_')
    if len(parts) >= 3 and parts[0] == "rate":
        rating = int(parts[1])
        message_id = parts[2]
        user_id = query.from_user.id
        timestamp = datetime.now()
        
        # Log the rating
        log_to_csv({
            'timestamp': timestamp.isoformat(),
            'user_id': user_id,
            'action': 'rating',
            'content': str(rating),
            'message_id': message_id,
            'video_id': 'from_button',
            'extra_data': 'button_rating'
        })
        
        rating_stars = "⭐" * rating
        await query.edit_message_text(
            f"✅ **Rated:** {rating_stars} ({rating}/5)\n\n"
            f"💡 **Add tags:** `/t funny relatable deep`\n"
            f"📊 **Check stats:** `/stats`\n"
            f"🧠 **Get insights:** `/insights`"
        )

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle text messages (check for hashtags)"""
    text = update.message.text
    
    # Check for hashtags
    if '#' in text:
        hashtags = [word[1:] for word in text.split() if word.startswith('#')]
        if hashtags:
            user_id = update.effective_user.id
            timestamp = datetime.now()
            
            log_to_csv({
                'timestamp': timestamp.isoformat(),
                'user_id': user_id,
                'action': 'hashtag',
                'content': ', '.join(hashtags),
                'message_id': update.message.message_id,
                'video_id': '',
                'extra_data': f"original_text: {text[:100]}"
            })
            
            await update.message.reply_text(f"🏷️ **Hashtags detected:** {', '.join(['#' + tag for tag in hashtags])}")
    else:
        await update.message.reply_text(
            "👋 **BhoolaBot v2**\n\n"
            "Try:\n"
            "• `/help` - See all commands\n"
            "• Forward a reel for tracking\n"
            "• `/stats` - Check your patterns"
        )

def main():
    """Main function"""
    print("🔥 Starting BhoolaBot v2...")
    print("📱 This extends your existing bot with reel watching!")
    
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    
    # Add all handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("t", t_command))
    app.add_handler(CommandHandler("r", r_command))
    app.add_handler(CommandHandler("rel", rel_command))
    app.add_handler(CommandHandler("stats", stats_command))
    app.add_handler(CommandHandler("insights", insights_command))
    app.add_handler(MessageHandler(filters.VIDEO, handle_video))
    app.add_handler(CallbackQueryHandler(handle_rating_callback))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    
    print("✅ BhoolaBot v2 is running!")
    print("🎯 Your familiar commands work, plus new reel features!")
    
    app.run_polling()

if __name__ == "__main__":
    main()
