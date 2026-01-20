"""
BhoolaBot Integration Bridge
Connects your existing bots with BhoolaVibes Tracker capabilities
"""

import asyncio
import logging
import os
import json
import csv
from datetime import datetime
from typing import Optional, List

# Simple integration - no complex dependencies
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class BhoolaIntegration:
    """Bridge between existing bot and BhoolaVibes Tracker"""
    
    def __init__(self):
        self.workspace_root = "/Users/abhichauhan/Desktop/BhoolaReelsAI"
        self.tracker_root = f"{self.workspace_root}/BhoolaVibes_Tracker"
        self.storage_path = f"{self.workspace_root}/storage"
        
        # Check what's available
        self.has_tracker = os.path.exists(f"{self.tracker_root}/main.py")
        self.has_storage = os.path.exists(self.storage_path)
        
        # Ensure storage exists
        os.makedirs(self.storage_path, exist_ok=True)
        
        logger.info(f"🔗 BhoolaIntegration initialized")
        logger.info(f"   Tracker available: {self.has_tracker}")
        logger.info(f"   Storage available: {self.has_storage}")
    
    def get_integration_status(self):
        """Get status of integration capabilities"""
        status = {
            "existing_bot": os.path.exists(f"{self.workspace_root}/interfaces/telegram_handler.py"),
            "bhoola_tracker": self.has_tracker,
            "storage_system": self.has_storage,
            "enhanced_bot": os.path.exists(f"{self.workspace_root}/enhanced_bhoola_bot.py")
        }
        
        return status
    
    def get_usage_recommendations(self):
        """Get recommendations for which bot to use"""
        status = self.get_integration_status()
        
        recommendations = []
        
        if status["bhoola_tracker"] and status["enhanced_bot"]:
            recommendations.append({
                "option": "🚀 Enhanced BhoolaBot (Recommended)",
                "command": "cd /Users/abhichauhan/Desktop/BhoolaReelsAI && python enhanced_bhoola_bot.py",
                "features": [
                    "All your existing /t, /r, /rel commands",
                    "Advanced reel analysis with ratings",
                    "AI insights and daily summaries", 
                    "Backward compatibility with your data",
                    "Revolutionary consumption pattern learning"
                ],
                "description": "Best of both worlds - your familiar commands + AI superpowers"
            })
        
        if status["bhoola_tracker"]:
            recommendations.append({
                "option": "🧠 Pure BhoolaVibes Tracker",
                "command": f"cd {self.tracker_root} && python setup.py && python main.py",
                "features": [
                    "Pure reel analysis system",
                    "Advanced multi-modal AI",
                    "Comprehensive insights engine",
                    "Modular analyzer architecture"
                ],
                "description": "Cutting-edge AI system for content consumption analysis"
            })
        
        if status["existing_bot"]:
            recommendations.append({
                "option": "🔧 Original Bot (Legacy)",
                "command": "cd /Users/abhichauhan/Desktop/BhoolaReelsAI/interfaces && python telegram_handler.py",
                "features": [
                    "Simple tagging with /t",
                    "Basic rating with /r", 
                    "Relationship tracking with /rel",
                    "Lightweight and fast"
                ],
                "description": "Your original bot - reliable and simple"
            })
        
        return recommendations
    
    def create_migration_guide(self):
        """Create a guide for migrating data between systems"""
        guide = """
# 🔄 BhoolaBot Migration Guide

## Current Data Location:
- **Tags & Ratings**: `{storage}/reel_logs.csv`
- **Relationships**: `{storage}/contact_profiles.json`
- **Enhanced Data**: `{tracker}/data/` (if using BhoolaVibes Tracker)

## Migration Options:

### Option 1: Keep Using Enhanced Bot (Recommended)
The enhanced bot automatically reads your existing data while adding new features.
- ✅ No migration needed
- ✅ All old commands work
- ✅ New features available
- ✅ Data stays compatible

### Option 2: Pure BhoolaVibes Tracker
Your existing data stays in storage/, new data goes to tracker/data/
- 📊 Advanced analytics on new data
- 🔄 Manual import needed for historical analysis

### Option 3: Multiple Bots
Run both systems simultaneously:
- 🤖 Enhanced bot for daily use
- 🧠 Pure tracker for deep analysis
- 📱 Original bot as backup

## Commands Comparison:

| Feature | Original | Enhanced | Pure Tracker |
|---------|----------|----------|--------------|
| `/t tag1 tag2` | ✅ | ✅ | ❌ |
| `/r 4` | ✅ | ✅ | ❌ |
| `/rel name type` | ✅ | ✅ | ❌ |
| Video analysis | ❌ | ✅ | ✅ |
| AI insights | ❌ | ✅ | ✅ |
| Multi-modal AI | ❌ | ✅ | ✅ |
| Daily summaries | ❌ | ✅ | ✅ |

""".format(storage=self.storage_path, tracker=self.tracker_root)
        
        return guide
    
    def analyze_existing_data(self):
        """Analyze your existing bot data"""
        stats = {
            "total_entries": 0,
            "unique_users": set(),
            "actions": {"tag": 0, "rating": 0, "hashtag": 0},
            "date_range": {"first": None, "last": None},
            "recent_activity": []
        }
        
        csv_path = f"{self.storage_path}/reel_logs.csv"
        if os.path.exists(csv_path):
            try:
                with open(csv_path, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        stats["total_entries"] += 1
                        stats["unique_users"].add(row.get("user_id", ""))
                        
                        action = row.get("action", "").lower()
                        if action in stats["actions"]:
                            stats["actions"][action] += 1
                        
                        # Track dates
                        try:
                            timestamp = datetime.fromisoformat(row.get("timestamp", ""))
                            if stats["date_range"]["first"] is None or timestamp < stats["date_range"]["first"]:
                                stats["date_range"]["first"] = timestamp
                            if stats["date_range"]["last"] is None or timestamp > stats["date_range"]["last"]:
                                stats["date_range"]["last"] = timestamp
                            
                            # Recent activity (last 5 entries)
                            if len(stats["recent_activity"]) < 5:
                                stats["recent_activity"].append({
                                    "timestamp": timestamp.strftime("%Y-%m-%d %H:%M"),
                                    "action": action,
                                    "content": row.get("content", "")[:50]
                                })
                        except:
                            pass
            except Exception as e:
                logger.error(f"Error reading CSV: {e}")
        
        # Convert set to count
        stats["unique_users"] = len(stats["unique_users"])
        
        return stats
    
    def get_quick_start_commands(self):
        """Get quick start commands for each bot option"""
        return {
            "enhanced": [
                "cd /Users/abhichauhan/Desktop/BhoolaReelsAI",
                "python enhanced_bhoola_bot.py"
            ],
            "tracker": [
                "cd /Users/abhichauhan/Desktop/BhoolaReelsAI/BhoolaVibes_Tracker", 
                "python setup.py",
                "python main.py"
            ],
            "original": [
                "cd /Users/abhichauhan/Desktop/BhoolaReelsAI/interfaces",
                "python telegram_handler.py"
            ]
        }

def main():
    """Main function to show integration status"""
    print("🔗 BhoolaBot Integration Analysis")
    print("=" * 50)
    
    integration = BhoolaIntegration()
    
    # Show status
    status = integration.get_integration_status()
    print("📊 System Status:")
    for component, available in status.items():
        icon = "✅" if available else "❌"
        print(f"   {icon} {component.replace('_', ' ').title()}")
    
    print("\n" + "=" * 50)
    
    # Show data analysis
    data_stats = integration.analyze_existing_data()
    print("📈 Your Existing Data:")
    print(f"   📝 Total entries: {data_stats['total_entries']}")
    print(f"   👤 Unique users: {data_stats['unique_users']}")
    print(f"   🏷️ Tags: {data_stats['actions']['tag']}")
    print(f"   ⭐ Ratings: {data_stats['actions']['rating']}")
    print(f"   # Hashtags: {data_stats['actions']['hashtag']}")
    
    if data_stats['recent_activity']:
        print("\n   📋 Recent Activity:")
        for activity in data_stats['recent_activity']:
            print(f"      {activity['timestamp']} - {activity['action']}: {activity['content']}")
    
    print("\n" + "=" * 50)
    
    # Show recommendations
    recommendations = integration.get_usage_recommendations()
    print("🚀 Usage Recommendations:")
    
    for i, rec in enumerate(recommendations, 1):
        print(f"\n{i}. {rec['option']}")
        print(f"   Command: {rec['command']}")
        print(f"   Description: {rec['description']}")
        print("   Features:")
        for feature in rec['features']:
            print(f"      • {feature}")
    
    print("\n" + "=" * 50)
    print("💡 Quick Start Commands:")
    
    commands = integration.get_quick_start_commands()
    for bot_type, cmd_list in commands.items():
        print(f"\n🤖 {bot_type.title()} Bot:")
        for cmd in cmd_list:
            print(f"   {cmd}")
    
    print("\n" + "=" * 50)
    print("🎯 Recommendation: Use the Enhanced BhoolaBot for the best experience!")
    print("   It combines all your existing features with AI superpowers.")

if __name__ == "__main__":
    main()
