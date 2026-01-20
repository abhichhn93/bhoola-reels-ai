# BhoolaVibes Tracker
## Revolutionary AI System for Learning from Social Media Consumption Patterns

### 🎯 Overview
A modular system that learns from your social media consumption patterns to understand your emotional triggers, humor preferences, and cultural context. Watch reels on phone → Forward to Telegram bot → Mac processes locally → AI learns your creative DNA.

### 🚀 Quick Start

**1. Setup (First time only):**
```bash
# Clone or navigate to the project
cd BhoolaVibes_Tracker

# Run system test to verify dependencies
python test_system.py

# Install dependencies and configure
python setup.py

# Start the tracker
python main.py
```

**2. Usage:**
1. Find your bot on Telegram (created during setup)
2. Send `/start` to initialize
3. Forward Instagram reels to the bot
4. Rate reels 1-5 stars when prompted
5. Add tags like `#funny #deep #cringe`
6. Get insights with `/insights` command

### 🏗️ Architecture
```
Phone (Instagram) → Telegram Bot → Mac Processing Pipeline:
├── Core Bot (Telegram handler)
├── Analyzers (modular processing)
├── Storage (local data)
├── Insights (daily summaries)
└── Config (settings & toggles)
```

### 📊 Features by Phase

**✅ Phase 1: Basic Tracking (Ready Now)**
- Telegram bot for reel forwarding
- Rating system (1-5 stars)
- Tag collection and categorization
- Basic metadata analysis
- User statistics and insights
- Daily summaries

**🔄 Phase 2: Content Analysis (In Development)**
- Audio transcription (Whisper)
- Text extraction (OCR)
- Music recognition
- Visual scene detection

**🔮 Phase 3: Advanced Intelligence (Future)**
- Comment sentiment analysis
- Aesthetic pattern recognition
- Viral prediction engine
- Cross-platform expansion

### 🛠️ Commands

**Bot Commands:**
- `/start` - Initialize the bot
- `/help` - Show help message
- `/stats` - View your tracking statistics
- `/insights` - Get AI insights about your preferences
- `/status` - Check analyzer status

**Usage Pattern:**
1. Forward reel → Rate with stars → Optionally add tags
2. Check `/stats` for progress
3. Get `/insights` when you have 3+ rated reels

### 📁 Project Structure
```
BhoolaVibes_Tracker/
├── main.py                    # Entry point
├── setup.py                   # Setup and configuration
├── test_system.py             # System verification
├── requirements.txt           # Dependencies
├── .env.example              # Environment template
├── src/                      # Core modules
│   ├── telegram_bot.py       # Bot handler
│   ├── config_manager.py     # Configuration
│   ├── data_manager.py       # Data operations
│   └── insight_engine.py     # AI insights
├── analyzers/                # Modular analyzers
│   ├── base_analyzer.py      # Base class
│   ├── basic_analyzer.py     # Phase 1 (active)
│   ├── audio_analyzer.py     # Phase 2 (placeholder)
│   ├── visual_analyzer.py    # Phase 2 (placeholder)
│   └── analyzer_manager.py   # Coordination
├── data/                     # Local storage
├── logs/                     # Application logs
└── config/                   # Configuration files
```

### 🔧 Configuration

**Environment Variables (.env):**
```bash
TELEGRAM_BOT_TOKEN=your_bot_token_from_botfather
TELEGRAM_CHAT_ID=your_chat_id_optional
LOG_LEVEL=INFO
```

**Configuration File (config/config.json):**
```json
{
  "analyzers": {
    "whisper_enabled": true,
    "ocr_enabled": true,
    "visual_analysis_enabled": false,
    "music_analysis_enabled": false
  },
  "insights": {
    "daily_summary_enabled": true,
    "min_reels_for_insights": 3
  }
}
```

### 🔒 Privacy & Safety

**🔐 100% Local Processing:**
- All analysis happens on your Mac
- No cloud uploads or external APIs
- Complete data ownership and control

**📱 Instagram-Safe Design:**
- No unauthorized scraping or login required
- Manual forwarding only (you control what gets analyzed)
- No automated interactions with Instagram

**🔍 Transparent Data:**
- All data stored as readable JSON files
- Easy to examine, export, or delete
- Clear logs of all operations

### 📈 Example Insights

After rating 10+ reels, you might see:
```
🧠 Your BhoolaVibes Insights

⭐ Rating Patterns:
• Average rating: 3.2/5
• 📈 Your ratings are improving over time!
• 🔥 7/12 reels rated 4+ stars (58%)

🏷️ Your Content DNA:
• funny: 4.1⭐ (5 reels)
• deep: 3.8⭐ (3 reels)
• relatable: 4.0⭐ (4 reels)

⏰ Your Viewing Patterns:
• You're a night owl (most active at 23:00)
• 🔥 3-day activity streak!
• 8 reels this week

🤖 AI Recommendations:
• Look for more funny content
• You have great taste! Trust your instincts
• Keep rating and tagging for better insights!
```

### 🚨 Troubleshooting

**Common Issues:**

1. **"No module named 'telegram'"**
   ```bash
   pip install python-telegram-bot
   ```

2. **"TELEGRAM_BOT_TOKEN is required"**
   - Get token from @BotFather on Telegram
   - Run `python setup.py` to configure

3. **"Configuration not found"**
   ```bash
   python setup.py  # Re-run setup
   ```

4. **Bot not responding**
   - Check bot token is correct
   - Verify internet connection
   - Check logs in `logs/bhoola_vibes.log`

### 🔍 System Test
Run the comprehensive system test:
```bash
python test_system.py
```

Expected output:
```
🔥 BhoolaVibes Tracker - System Tests
==================================================
✅ Directory Structure
✅ Imports  
✅ Configuration (with token)
✅ Analyzers
✅ Data Manager
✅ Insight Engine

📊 Results: 6/6 tests passed
🎉 All tests passed! System is ready.
```

### 🚀 Getting Started Guide

**Step 1: Create Telegram Bot**
1. Open Telegram and message @BotFather
2. Send `/newbot`
3. Choose name: "YourName BhoolaVibes Tracker"
4. Choose username: "yourname_bhoola_bot"
5. Copy the bot token

**Step 2: Setup System**
```bash
python setup.py
# Enter your bot token when prompted
```

**Step 3: Start Tracking**
```bash
python main.py
```

**Step 4: Begin Learning**
1. Find your bot in Telegram
2. Send `/start` 
3. Forward your first reel
4. Rate it and add tags
5. Watch your AI learn!

### 🎯 What Makes This Revolutionary

**🧠 Personal AI Evolution:**
- Learns YOUR specific taste, not generic patterns
- Understands cultural context and humor styles
- Adapts as your preferences evolve

**🔍 Multi-Modal Intelligence:**
- Audio: Transcribes dialogue, detects music
- Visual: Analyzes scenes, colors, aesthetics  
- Text: Extracts captions, comments, hashtags
- Behavioral: Tracks watch time, save patterns

**🌍 Cultural Authenticity:**
- Handles code-switching (Hindi/English/Urdu)
- Understands regional humor and references
- Respects cultural context vs appropriation

**📊 Actionable Insights:**
- "You save content with melancholic Urdu poetry + rain visuals"
- "Your humor peaks with behavioral observations, not wordplay"
- "Tuesday nights: You prefer deeper content over comedy"

### 💡 Future Vision

**Phase 2 Roadmap:**
- Whisper audio transcription
- OCR text extraction
- Music pattern recognition
- Visual scene analysis

**Phase 3 Expansion:**
- YouTube Shorts integration
- Twitter/X content analysis
- Reddit thread patterns
- TikTok consumption tracking

**Phase 4 Intelligence:**
- Content generation in your style
- Trend prediction engine
- Creative collaboration AI
- Personal brand evolution

### 🤝 Contributing

This is a personal project, but the architecture is designed to be:
- **Modular**: Easy to add new analyzers
- **Extensible**: Simple cross-platform expansion
- **Privacy-first**: All processing stays local
- **Cultural-aware**: Handles multilingual content

### 📄 License

Personal project - Use responsibly and respect content creators' rights.

---

**🔥 Start your journey to understand your creative DNA today!**

Forward your first reel and watch your AI begin to understand what truly moves you.
