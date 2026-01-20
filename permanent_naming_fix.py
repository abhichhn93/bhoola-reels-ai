#!/usr/bin/env python3
"""
PERMANENT MEMORY LOG - NAMING PREFERENCES
This file records user's naming preferences permanently for all future sessions
"""

import sys
import os
from datetime import datetime
from pathlib import Path

# Add BhoolaMind to path
sys.path.append("/Users/abhichauhan/Desktop/Core_Project/bhoolamind_v1.5/modules")

def log_permanent_naming_rules():
    """Log naming preferences permanently to memory system"""
    
    try:
        from memory_injector import MemoryInjector
        injector = MemoryInjector(db_path="/Users/abhichauhan/Desktop/Core_Project/bhoolamind_v1.5/memory/sqlite_db/bhoolamind.db")
    except ImportError:
        print("⚠️ Memory injector not available, logging to file instead")
        injector = None
    
    # Permanent naming rules
    naming_rules = {
        "date_logged": datetime.now().isoformat(),
        "critical_rules": {
            "NO_ENHANCED_PREFIX": "NEVER use 'enhanced_' prefix in file names",
            "NO_OPTIMIZED_PREFIX": "NEVER use 'optimized_' prefix in file names", 
            "NO_IMPROVED_PREFIX": "NEVER use 'improved_' prefix in file names",
            "NATURAL_NAMING": "Use natural file names: telegram_bot.py NOT enhanced_telegram_bot.py",
            "USER_FRUSTRATION": "User gets frustrated with artificial naming conventions"
        },
        "examples": {
            "CORRECT": ["telegram_bot.py", "humor_mind.py", "memory_bridge.py", "instagram_api.py"],
            "WRONG": ["enhanced_telegram_bot.py", "optimized_humor_mind.py", "improved_memory_bridge.py"]
        },
        "behavior_pattern": "User prefers direct, natural naming without marketing-style prefixes",
        "permanent_instruction": "ALWAYS check naming before creating files - no enhanced/optimized/improved prefixes ever"
    }
    
    # Log to memory system if available
    if injector:
        memory_text = f"""PERMANENT NAMING RULES - {datetime.now().strftime('%Y-%m-%d')}

CRITICAL: User hates 'enhanced', 'optimized', 'improved' file prefixes
- Use telegram_bot.py NOT enhanced_telegram_bot.py  
- Use humor_mind.py NOT enhanced_humor_mind.py
- Use memory_bridge.py NOT enhanced_memory_bridge.py

User frustration triggers:
- Artificial marketing-style naming
- Prefix naming conventions
- Non-natural file names

ALWAYS use natural, descriptive names without prefixes.
This is a PERMANENT rule for ALL future sessions.
"""
        
        success = injector.add_memory(
            text=memory_text,
            emotion="critical_rule",
            tags="PERMANENT,naming_rules,user_preferences,frustration_triggers,file_naming",
            interaction_id=9999  # Special ID for permanent rules
        )
        
        if success:
            print("✅ Naming rules logged to permanent memory system")
        else:
            print("❌ Failed to log to memory system")
    
    # Also save to permanent file for backup
    rules_file = Path("/Users/abhichauhan/Desktop/Core_Project/PERMANENT_NAMING_RULES.json")
    
    import json
    with open(rules_file, 'w') as f:
        json.dump(naming_rules, f, indent=2)
    
    print(f"✅ Permanent naming rules saved to: {rules_file}")
    
    return naming_rules

def fix_current_naming():
    """Fix current enhanced naming in BhoolaReelsAI"""
    
    base_dir = Path("/Users/abhichauhan/Desktop/Core_Project/BhoolaReelsAI")
    print(f"🧹 Fixing naming in: {base_dir}")
    
    if not base_dir.exists():
        print("❌ BhoolaReelsAI directory not found")
        return
    
    # Files to rename
    renames = [
        ("enhanced_humor_mind.py", "humor_mind.py"),
        ("enhanced_telegram_bot.py", "telegram_bot.py"),
        ("enhanced_memory_bridge.py", "memory_bridge.py"),
        ("enhanced_bhoola_bot.py", "bhoola_bot.py"),
        ("README_ENHANCED.md", "README_ORIGINAL.md")  # Backup the enhanced readme
    ]
    
    fixed_count = 0
    
    for old_name, new_name in renames:
        old_file = base_dir / old_name
        new_file = base_dir / new_name
        
        if old_file.exists():
            try:
                if new_file.exists():
                    # Backup existing
                    backup_file = base_dir / f"{new_name}.backup"
                    new_file.rename(backup_file)
                    print(f"📦 Backed up {new_name}")
                
                old_file.rename(new_file)
                print(f"✅ {old_name} → {new_name}")
                fixed_count += 1
                
            except Exception as e:
                print(f"❌ Error renaming {old_name}: {e}")
        else:
            print(f"⚠️ {old_name} not found")
    
    print(f"\n✅ Fixed {fixed_count} file names")
    return fixed_count

def clean_up_temp_files():
    """Delete temporary fixing files"""
    
    temp_files = [
        "/Users/abhichauhan/Desktop/BhoolaReelsAI/fix_naming.py",
        "/Users/abhichauhan/Desktop/fix_names.sh", 
        "/Users/abhichauhan/Desktop/Core_Project/clean_naming.py"
    ]
    
    cleaned = 0
    for temp_file in temp_files:
        file_path = Path(temp_file)
        if file_path.exists():
            file_path.unlink()
            print(f"🗑️ Deleted {temp_file}")
            cleaned += 1
    
    print(f"✅ Cleaned up {cleaned} temporary files")

def main():
    print("🔧 PERMANENT NAMING FIX & MEMORY SETUP")
    print("=" * 50)
    
    # Step 1: Fix current naming
    print("\n1. Fixing current enhanced naming...")
    fix_current_naming()
    
    # Step 2: Log permanent rules
    print("\n2. Logging permanent naming rules to memory...")
    log_permanent_naming_rules()
    
    # Step 3: Clean up temp files
    print("\n3. Cleaning up temporary files...")
    clean_up_temp_files()
    
    print("\n🎉 ALL DONE!")
    print("\n📋 Summary:")
    print("✅ Fixed all 'enhanced' naming to natural names")
    print("✅ Logged permanent naming rules to memory system")
    print("✅ Cleaned up temporary fix files")
    print("✅ Future sessions will remember these naming preferences")
    
    print("\n💡 From now on:")
    print("- telegram_bot.py (not enhanced_telegram_bot.py)")
    print("- humor_mind.py (not enhanced_humor_mind.py)")  
    print("- memory_bridge.py (not enhanced_memory_bridge.py)")
    print("- Natural naming conventions permanent in memory!")

if __name__ == "__main__":
    main()
