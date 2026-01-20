#!/usr/bin/env python3
"""
GLOBAL AI MEMORY SYSTEM
Creates a portable memory system that works from ANY directory
"""

import os
import sys
import json
import shutil
from pathlib import Path
import datetime

def create_global_memory_system():
    """Create a global memory system that works from anywhere"""
    
    home_dir = Path.home()
    current_memory_path = Path("/Users/abhichauhan/Desktop/BhoolaReelsAI")
    
    # Create hidden global directory
    global_memory_dir = home_dir / ".abhichauhan_ai_memory"
    global_memory_dir.mkdir(exist_ok=True)
    
    print("🌍 CREATING GLOBAL AI MEMORY SYSTEM...")
    print("=" * 50)
    
    # 1. Create config file with current location
    config = {
        "primary_memory_location": str(current_memory_path),
        "user": "Abhichauhan",
        "project": "BhoolaReelsAI", 
        "created": datetime.datetime.now().isoformat(),
        "backup_locations": [
            str(home_dir / "Desktop" / "core_project"),
            str(home_dir / "Desktop" / "bularis_AI"),
            str(home_dir / "Documents" / "BhoolaReelsAI")
        ]
    }
    
    config_file = global_memory_dir / "memory_location.json"
    with open(config_file, 'w') as f:
        json.dump(config, f, indent=2)
    
    print(f"✅ Created global config: {config_file}")
    
    # 2. Copy critical memory files to global location
    critical_files = [
        "MASTER_AI_MEMORY.md",
        "load_context.py",
        "auto_update_memory.py"
    ]
    
    for file_name in critical_files:
        source = current_memory_path / file_name
        dest = global_memory_dir / file_name
        
        if source.exists():
            shutil.copy2(source, dest)
            print(f"✅ Backed up: {file_name}")
    
    # 3. Create universal detector script
    universal_detector = global_memory_dir / "detect_ai_memory_anywhere.py"
    
    detector_content = '''#!/usr/bin/env python3
"""
UNIVERSAL AI MEMORY DETECTOR
Works from ANY directory to find and load Abhichauhan's memory system
"""

import os
import sys
import json
import subprocess
from pathlib import Path

def find_memory_system():
    """Find the AI memory system from anywhere"""
    
    # Check global config first
    global_config = Path.home() / ".abhichauhan_ai_memory" / "memory_location.json"
    
    if global_config.exists():
        with open(global_config, 'r') as f:
            config = json.load(f)
        
        primary_location = Path(config['primary_memory_location'])
        
        # Check primary location
        if primary_location.exists():
            return str(primary_location)
        
        # Check backup locations
        for backup in config.get('backup_locations', []):
            backup_path = Path(backup)
            if backup_path.exists() and (backup_path / "MASTER_AI_MEMORY.md").exists():
                return str(backup_path)
    
    # Fallback: search common locations
    search_locations = [
        Path.home() / "Desktop" / "BhoolaReelsAI",
        Path.home() / "Desktop" / "core_project",
        Path.home() / "Desktop" / "bularis_AI",
        Path.home() / "Documents" / "BhoolaReelsAI",
        Path.cwd(),  # Current directory
    ]
    
    for location in search_locations:
        if location.exists() and (location / "MASTER_AI_MEMORY.md").exists():
            return str(location)
    
    return None

def load_memory_from_anywhere():
    """Load AI memory from any location"""
    
    print("🔍 SEARCHING FOR AI MEMORY SYSTEM...")
    
    memory_location = find_memory_system()
    
    if memory_location:
        print(f"✅ FOUND AI MEMORY SYSTEM!")
        print(f"📁 Location: {memory_location}")
        print()
        
        # Load the context
        try:
            result = subprocess.run(
                [sys.executable, "load_context.py"], 
                cwd=memory_location, 
                capture_output=True, 
                text=True
            )
            
            if result.returncode == 0:
                print(result.stdout)
                return True
            else:
                print(f"❌ Error loading context: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"❌ Error running context loader: {e}")
            return False
    else:
        print("❌ AI MEMORY SYSTEM NOT FOUND!")
        print()
        print("🔍 Searched locations:")
        print("   - ~/Desktop/BhoolaReelsAI")
        print("   - ~/Desktop/core_project") 
        print("   - ~/Desktop/bularis_AI")
        print("   - ~/Documents/BhoolaReelsAI")
        print("   - Current directory")
        print()
        print("💡 If you moved the project, update the config:")
        config_path = Path.home() / ".abhichauhan_ai_memory" / "memory_location.json"
        print(f"   Edit: {config_path}")
        return False

if __name__ == "__main__":
    load_memory_from_anywhere()
'''
    
    with open(universal_detector, 'w') as f:
        f.write(detector_content)
    
    # Make it executable
    universal_detector.chmod(0o755)
    
    print(f"✅ Created universal detector: {universal_detector}")
    
    # 4. Create shell alias setup
    alias_setup = global_memory_dir / "setup_alias.sh"
    
    alias_content = f'''#!/bin/bash
# Add this to your ~/.zshrc to load AI memory from anywhere

# AI Memory alias
alias load_ai_memory="python {universal_detector}"
alias ai_memory="python {universal_detector}"

echo "✅ AI Memory aliases added!"
echo "Usage: load_ai_memory (from any directory)"
'''
    
    with open(alias_setup, 'w') as f:
        f.write(alias_content)
    
    alias_setup.chmod(0o755)
    
    print(f"✅ Created alias setup: {alias_setup}")
    
    print()
    print("🎯 GLOBAL MEMORY SYSTEM CREATED!")
    print("=" * 40)
    print("📍 From ANY directory, run:")
    print(f"   python {universal_detector}")
    print()
    print("🔧 To add permanent alias:")
    print(f"   source {alias_setup}")
    print('   echo "alias load_ai_memory=\\"python ' + str(universal_detector) + '\\"" >> ~/.zshrc')
    print()
    print("✅ Tomorrow you can work from core_project and still access all memory!")
    
    return str(universal_detector)

if __name__ == "__main__":
    create_global_memory_system()
