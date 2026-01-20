#!/usr/bin/env python3
"""
AI Learning Vault Manager
Automatically saves and updates behavioral learning data
"""

import os
import json
from datetime import datetime
from pathlib import Path

class LearningVaultManager:
    def __init__(self, vault_path="/Users/abhichauhan/Desktop/BhoolaReelsAI/AI_LEARNING_VAULT"):
        self.vault_path = Path(vault_path)
        self.daily_path = self.vault_path / "daily_learnings"
        self.behavioral_path = self.vault_path / "behavioral_patterns"
        self.humor_path = self.vault_path / "humor_feedback"
        
        # Ensure all directories exist
        for path in [self.daily_path, self.behavioral_path, self.humor_path]:
            path.mkdir(parents=True, exist_ok=True)
    
    def log_daily_learning(self, content, category="general"):
        """Log a learning entry for today"""
        today = datetime.now().strftime("%Y-%m-%d")
        log_file = self.daily_path / f"{today}_learning_log.md"
        
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        # Create or append to today's log
        if log_file.exists():
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(f"\n\n## 📝 **{timestamp} - {category.title()} Learning:**\n")
                f.write(f"{content}\n")
        else:
            # Create new daily log
            header = f"""# Daily Learning Log - {today}
## AI Learning Session with Abhichaurhan

**Date:** {today}  
**Session Type:** Continuous learning  
**Last Updated:** {timestamp}  

---

## 📝 **{timestamp} - {category.title()} Learning:**
{content}

---

*All learnings saved to AI_LEARNING_VAULT for future reference*"""
            
            with open(log_file, 'w', encoding='utf-8') as f:
                f.write(header)
    
    def log_humor_feedback(self, original_joke, feedback, result):
        """Log humor feedback for pattern learning"""
        today = datetime.now().strftime("%Y-%m-%d")
        humor_file = self.humor_path / f"humor_feedback_{today}.md"
        
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        entry = f"""
## 🎭 **{timestamp} - Humor Feedback Entry:**

**Original Joke:**
> {original_joke}

**User Feedback:**
{feedback}

**Result:** {result}

**Pattern Learning:**
- {'✅ Success' if result == 'approved' else '❌ Needs improvement'}
- Key insight: {feedback[:100]}...

---
"""
        
        if humor_file.exists():
            with open(humor_file, 'a', encoding='utf-8') as f:
                f.write(entry)
        else:
            header = f"""# Humor Feedback Log - {today}
## Comedy Pattern Learning

**Date:** {today}  
**Purpose:** Track what humor works and why  

---
{entry}"""
            with open(humor_file, 'w', encoding='utf-8') as f:
                f.write(header)
    
    def update_behavioral_pattern(self, pattern_type, insight):
        """Update behavioral patterns file"""
        pattern_file = self.behavioral_path / f"{pattern_type}_patterns.md"
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        update_entry = f"""
## 📅 **{timestamp} Update:**
{insight}

---
"""
        
        if pattern_file.exists():
            with open(pattern_file, 'a', encoding='utf-8') as f:
                f.write(update_entry)
        else:
            header = f"""# {pattern_type.title()} Patterns
## Behavioral Learning Database

**Created:** {timestamp}  
**Purpose:** Track {pattern_type} behavioral patterns  

---
{update_entry}"""
            with open(pattern_file, 'w', encoding='utf-8') as f:
                f.write(header)
    
    def get_vault_status(self):
        """Get status of learning vault"""
        status = {
            "total_daily_logs": len(list(self.daily_path.glob("*.md"))),
            "total_humor_logs": len(list(self.humor_path.glob("*.md"))),
            "total_behavioral_files": len(list(self.behavioral_path.glob("*.md"))),
            "vault_location": str(self.vault_path),
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        return status

# Example usage
if __name__ == "__main__":
    vault = LearningVaultManager()
    
    # Example logging
    vault.log_daily_learning(
        "User emphasized importance of complete listening before responding",
        "communication"
    )
    
    print("Learning vault status:", vault.get_vault_status())
