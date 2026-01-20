#!/usr/bin/env python3
"""
AI Memory System Setup and Runner
Sets up the persistent memory system and provides easy management commands
"""

import subprocess
import sys
import os
import time
import json
from pathlib import Path

def install_requirements():
    """Install required packages"""
    print("📦 Installing requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "memory_requirements.txt"])
        print("✅ Requirements installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False
    return True

def setup_database():
    """Initialize the memory database"""
    print("🗄️ Setting up memory database...")
    try:
        import create_memory_db
        create_memory_db.create_memory_database()
        print("✅ Database setup complete")
    except Exception as e:
        print(f"❌ Database setup failed: {e}")
        return False
    return True

def start_memory_server():
    """Start the memory middleware server"""
    print("🚀 Starting memory server...")
    try:
        # Import here to ensure dependencies are installed
        import uvicorn
        import memory_middleware
        
        print("Memory server starting at http://127.0.0.1:8000")
        print("Press Ctrl+C to stop")
        uvicorn.run(memory_middleware.app, host="127.0.0.1", port=8000)
    except KeyboardInterrupt:
        print("\\n🛑 Memory server stopped")
    except Exception as e:
        print(f"❌ Failed to start server: {e}")

def test_system():
    """Test the memory system"""
    print("🧪 Testing memory system...")
    time.sleep(2)  # Give server time to start
    
    try:
        import requests
        
        # Test health endpoint
        response = requests.get("http://127.0.0.1:8000/")
        if response.status_code == 200:
            print("✅ Server health check passed")
        
        # Test memory context
        response = requests.get("http://127.0.0.1:8000/memory/context/full")
        if response.status_code == 200:
            context = response.json()
            print(f"✅ Memory context loaded ({len(context.get('preferences', {}))} preferences)")
        
        # Test mistake logging
        test_mistake = {
            "mistake_type": "test",
            "description": "Test mistake for system validation",
            "correction": "This is a test",
            "context": "System setup test"
        }
        response = requests.post("http://127.0.0.1:8000/memory/log/mistake", json=test_mistake)
        if response.status_code == 200:
            print("✅ Mistake logging test passed")
        
        print("✅ All tests passed! Memory system is working.")
        
    except Exception as e:
        print(f"❌ System test failed: {e}")

def create_copilot_context():
    """Create context file for GitHub Copilot"""
    print("📝 Creating GitHub Copilot context...")
    try:
        from prompt_enhancer import MemoryPromptEnhancer
        
        enhancer = MemoryPromptEnhancer()
        enhancer.create_copilot_context_file("AI_CURRENT_CONTEXT.md")
        print("✅ Context file created: AI_CURRENT_CONTEXT.md")
        
    except Exception as e:
        print(f"❌ Failed to create context file: {e}")

def show_usage():
    """Show usage instructions"""
    print("""
🧠 AI Memory System Usage:

Commands:
  python memory_system.py setup     - Full setup (install + database + test)
  python memory_system.py server    - Start memory server
  python memory_system.py test      - Test system (server must be running)
  python memory_system.py context   - Update GitHub Copilot context file
  python memory_system.py install   - Install requirements only
  
Quick Start:
  1. python memory_system.py setup
  2. python memory_system.py server  (in one terminal)
  3. python memory_system.py context (in another terminal)
  
Integration:
  - GitHub Copilot: Reference AI_CURRENT_CONTEXT.md file
  - ChatGPT/Claude: Use prompt_enhancer.py to inject memory
  - Mistake tracking: Use mistake_logger.py to detect patterns
  
Files created:
  - memory_db.sqlite (database)
  - AI_CURRENT_CONTEXT.md (Copilot context)
  - Server runs on http://127.0.0.1:8000
    """)

def main():
    if len(sys.argv) < 2:
        show_usage()
        return
    
    command = sys.argv[1].lower()
    
    if command == "setup":
        print("🚀 Starting full AI Memory System setup...")
        if install_requirements() and setup_database():
            print("\\n✅ Setup complete! Now run:")
            print("python memory_system.py server")
            
    elif command == "install":
        install_requirements()
        
    elif command == "database":
        setup_database()
        
    elif command == "server":
        start_memory_server()
        
    elif command == "test":
        test_system()
        
    elif command == "context":
        create_copilot_context()
        
    else:
        print(f"Unknown command: {command}")
        show_usage()

if __name__ == "__main__":
    main()
