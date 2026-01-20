#!/usr/bin/env python3
"""
ONE-COMMAND CONTEXT LOADER
The only file any AI needs to run to get full project context
"""

import subprocess
import sys
from pathlib import Path

def load_context():
    """Load full project context with one command"""
    workspace = Path("/Users/abhichauhan/Desktop/BhoolaReelsAI")
    
    print("🤖 LOADING FULL BHOOLA REELS AI CONTEXT...")
    print("=" * 60)
    
    # 1. Auto-update memory
    print("📝 Step 1: Updating master memory...")
    try:
        result = subprocess.run([sys.executable, "auto_update_memory.py"], 
                              cwd=workspace, capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Memory updated successfully")
        else:
            print(f"⚠️  Memory update warning: {result.stderr}")
    except Exception as e:
        print(f"❌ Memory update failed: {e}")
    
    print()
    
    # 2. Load session context
    print("🧠 Step 2: Loading session context...")
    try:
        result = subprocess.run([sys.executable, "ai_session_startup.py"], 
                              cwd=workspace, capture_output=True, text=True)
        if result.returncode == 0:
            print(result.stdout)
        else:
            print(f"❌ Context loading failed: {result.stderr}")
    except Exception as e:
        print(f"❌ Context loading error: {e}")
    
    # 3. Show quick project status
    print("📊 PROJECT QUICK STATUS:")
    print("=" * 30)
    
    # Check key files exist
    key_files = [
        ("Master Memory", "MASTER_AI_MEMORY.md"),
        ("Enhanced Bot", "enhanced_bhoola_bot.py"),
        ("BhoolaVibes Tracker", "BhoolaVibes_Tracker/main.py"),
        ("Config", "config.yaml"),
        ("Requirements", "requirements.txt")
    ]
    
    for name, file_path in key_files:
        full_path = workspace / file_path
        status = "✅" if full_path.exists() else "❌"
        print(f"{status} {name}: {file_path}")
    
    print()
    print("🎯 READY TO CONTINUE WORK!")
    print("=" * 60)

if __name__ == "__main__":
    load_context()
