#!/bin/bash
# AUTO-DETECTION SCRIPT FOR BHOOLA REELS AI WORKSPACE
# This script automatically detects and loads the AI memory system

echo "🔍 Checking for AI Memory System..."

# Check if we're in the BhoolaReelsAI workspace
if [[ "$(basename "$PWD")" == "BhoolaReelsAI" ]] && [[ -f "MASTER_AI_MEMORY.md" ]]; then
    echo "✅ BhoolaReelsAI Memory System Detected!"
    echo "📋 Auto-loading context for AI..."
    
    # Try to run the context loader
    if command -v python3 &> /dev/null; then
        python3 auto_detect_memory.py
    elif command -v python &> /dev/null; then
        python auto_detect_memory.py
    else
        echo "⚠️ Python not found, but memory system exists"
        echo "📁 Key files: MASTER_AI_MEMORY.md, load_context.py"
        echo "💡 Run manually: python load_context.py"
    fi
    
    echo ""
    echo "🎯 READY FOR AI WORK!"
    echo "📋 Memory system active - no manual context loading needed"
else
    echo "❌ Not in BhoolaReelsAI workspace or memory system not found"
fi
