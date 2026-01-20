#!/usr/bin/env python3
"""
SMART AI CONTEXT WATCHER
Detects when an AI might be lost and automatically shows the memory system
"""

import os
import time
import sys
from pathlib import Path
import datetime

class AIContextWatcher:
    def __init__(self, workspace_path="/Users/abhichauhan/Desktop/BhoolaReelsAI"):
        self.workspace_path = Path(workspace_path)
        self.master_file = self.workspace_path / "MASTER_AI_MEMORY.md"
        self.warning_files = [
            "START_HERE_AI.md",
            "AI_READ_FIRST.md", 
            "DONT_FORGET_AI_MEMORY.md",
            "README.md"
        ]
        
    def detect_lost_ai_signals(self):
        """Detect patterns that suggest an AI doesn't know about the memory system"""
        signals = []
        
        # Check if master file was accessed recently
        if self.master_file.exists():
            last_modified = os.path.getmtime(self.master_file)
            hours_since_update = (time.time() - last_modified) / 3600
            
            if hours_since_update > 24:
                signals.append("Master memory not updated in 24+ hours")
        else:
            signals.append("CRITICAL: Master memory file missing!")
            
        return signals
    
    def show_memory_system_alert(self):
        """Show prominent alert about memory system"""
        print("\n" + "🚨" * 20)
        print("🤖 AI CONTEXT EMERGENCY DETECTED! 🤖")
        print("🚨" * 20)
        print()
        print("It looks like you might not know about the MEMORY SYSTEM!")
        print()
        print("📋 IMMEDIATE ACTION REQUIRED:")
        print("1. Run: python load_context.py")
        print("2. Read: MASTER_AI_MEMORY.md")
        print("3. Follow the session startup protocol")
        print()
        print("🎯 WHY THIS EXISTS:")
        print("User got frustrated with AIs forgetting context daily.")
        print("This system prevents you from asking for file names or project details.")
        print()
        print("📅 System created: 2025-07-15")
        print("👤 User: Abhichauhan")
        print("📁 Project: BhoolaReelsAI")
        print()
        print("🔥 USER'S PREDICTION (that came true):")
        print('    "Tomorrow you will forget that there was a thing called')
        print('     master AI memory you have created yourself."')
        print()
        print("✅ PROOF THE SYSTEM WORKS: You found this message!")
        print()
        print("�" * 20)
        print("RUN: python load_context.py NOW!")
        print("🚨" * 20)
        
    def run_smart_watch(self):
        """Run the smart watcher"""
        print("🔍 SMART AI CONTEXT WATCHER")
        print("=" * 40)
        
        # Check for lost AI signals
        signals = self.detect_lost_ai_signals()
        
        if signals:
            print("⚠️  WARNING: Potential context loss detected!")
            for signal in signals:
                print(f"   - {signal}")
            print()
            self.show_memory_system_alert()
        else:
            print("✅ AI context appears to be intact")
            print("📋 Memory system files present:")
            for warning_file in self.warning_files:
                file_path = self.workspace_path / warning_file
                status = "✅" if file_path.exists() else "❌"
                print(f"   {status} {warning_file}")
        
        print("=" * 40)
        return len(signals) == 0

def main():
    """Run the smart watcher"""
    watcher = AIContextWatcher()
    context_ok = watcher.run_smart_watch()
    
    if not context_ok:
        print("\n🎯 NEXT STEP: Run `python load_context.py` to restore full context!")
        sys.exit(1)
    else:
        print("\n✅ Context watcher complete. System appears healthy!")

if __name__ == "__main__":
    main()