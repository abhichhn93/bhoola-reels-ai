import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# Get your bot token from environment variable
BOT_TOKEN = "7956759525:AAHKAIhAvftbVTEFaS4L954JjM-YHUwWvi0"
# ➤ Simple /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello Bhoola! Bot is alive. Use /help for commands.")

# ➤ Help menu
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "📌 *Available Commands:*\n"
        "`/t <tag1> <tag2>` – Add tags to current message\n"
        "`/r <rating>` – Rate the reel or message (1-5)\n"
        "`/rel <name> <type>` – Set relationship with a person\n"
        "`/list_tags` – See available tags\n"
        "`/list_rels` – See known relationships\n"
    )
    await update.message.reply_markdown(help_text)

# ➤ Temporary stub for tag
async def t(update: Update, context: ContextTypes.DEFAULT_TYPE):
    args = context.args
    tags = ", ".join(args)
    await update.message.reply_text(f"✅ Tags added: {tags}")

# ➤ Temporary stub for rating
async def r(update: Update, context: ContextTypes.DEFAULT_TYPE):
    rating = context.args[0] if context.args else "?"
    await update.message.reply_text(f"🌟 Rating saved: {rating}/5")

# ➤ Temporary stub for relation
async def rel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    args = context.args
    if len(args) < 2:
        await update.message.reply_text("⚠️ Usage: /rel <name> <relation_type>")
    else:
        name, relation = args[0], args[1]
        await update.message.reply_text(f"👥 Relation set: {name} → {relation}")

# ➤ Setup and Run
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("t", t))
    app.add_handler(CommandHandler("r", r))
    app.add_handler(CommandHandler("rel", rel))
    app.run_polling()

if __name__ == "__main__":
    main()
    