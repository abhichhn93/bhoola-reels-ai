#!/usr/bin/env python3
"""
AUTOMATIC AI MEMORY DETECTION SYSTEM
Runs automatically when any AI starts working in this workspace
Detects and loads the master memory system without user intervention
"""

import os
import sys
from pathlib import Path
import datetime

class AutoMemoryDetector:
    def __init__(self):
        self.workspace = Path.cwd()
        self.memory_indicators = [
            "MASTER_AI_MEMORY.md",
            "load_context.py",
            "START_HERE_AI.md",
            "AI_READ_FIRST.md"
        ]
        
    def detect_memory_system(self):
        """Automatically detect if memory system exists"""
        found_indicators = []
        
        for indicator in self.memory_indicators:
            if (self.workspace / indicator).exists():
                found_indicators.append(indicator)
        
        return len(found_indicators) >= 2  # Need at least 2 indicators
    
    def auto_load_context(self):
        """Automatically load context without user intervention"""
        print("🔍 AUTO-DETECTING WORKSPACE MEMORY SYSTEM...")
        
        if self.detect_memory_system():
            print("✅ MEMORY SYSTEM DETECTED!")
            print("📋 Auto-loading project context...")
            
            # Try to run load_context.py
            try:
                import subprocess
                result = subprocess.run([sys.executable, "load_context.py"], 
                                      capture_output=True, text=True, cwd=self.workspace)
                
                if result.returncode == 0:
                    print("🤖 CONTEXT LOADED AUTOMATICALLY!")
                    print(result.stdout)
                    return True
                else:
                    print("⚠️ Context loading had issues, but memory system exists")
                    print("📁 Key files found:", ", ".join([f for f in self.memory_indicators if (self.workspace / f).exists()]))
                    return True
                    
            except Exception as e:
                print(f"⚠️ Auto-loading failed: {e}")
                print("📁 But memory system files exist - manual load with: python load_context.py")
                return True
        else:
            print("❌ No memory system detected in this workspace")
            return False

def auto_run():
    """Run automatic detection when imported or executed"""
    detector = AutoMemoryDetector()
    return detector.auto_load_context()

# Auto-run when this file is imported
if __name__ != "__main__":
    # This runs automatically when imported
    auto_run()

if __name__ == "__main__":
    # This runs when executed directly
    auto_run()
