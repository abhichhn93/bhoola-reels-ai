#!/usr/bin/env python3
"""
MASTER AI MEMORY AUTO-UPDATER
Automatically updates MASTER_AI_MEMORY.md with latest project data
"""

import os
import json
import datetime
from pathlib import Path
import re

class MasterMemoryUpdater:
    def __init__(self, workspace_path="/Users/abhichauhan/Desktop/BhoolaReelsAI"):
        self.workspace_path = Path(workspace_path)
        self.master_file = self.workspace_path / "MASTER_AI_MEMORY.md"
        self.current_date = datetime.datetime.now().strftime("%Y-%m-%d")
        
    def check_for_updates(self):
        """Check if updates are needed"""
        updates_needed = []
        
        # Check for new bitworthy files
        bitworthy_path = self.workspace_path / "outputs" / "bitworthy"
        if bitworthy_path.exists():
            new_files = self._get_new_bitworthy_files()
            if new_files:
                updates_needed.append(f"New bitworthy files: {len(new_files)}")
        
        # Check if date has changed
        if self._has_date_changed():
            updates_needed.append("Date changed")
            
        # Check for project structure changes
        if self._has_structure_changed():
            updates_needed.append("Project structure changed")
            
        return updates_needed
    
    def _get_new_bitworthy_files(self):
        """Get new bitworthy files since last update"""
        bitworthy_path = self.workspace_path / "outputs" / "bitworthy"
        today_files = []
        
        if bitworthy_path.exists():
            pattern = f"{self.current_date}_user_input_bitworthy.txt"
            for file in bitworthy_path.glob("*_user_input_bitworthy.txt"):
                if file.name >= pattern:  # Files from today or newer
                    today_files.append(file.name)
        
        return today_files
    
    def _has_date_changed(self):
        """Check if the date in master file is current"""
        if not self.master_file.exists():
            return True
            
        with open(self.master_file, 'r') as f:
            content = f.read()
            
        # Look for date pattern
        date_pattern = r'\*Auto-updated on: (\d{4}-\d{2}-\d{2})\*'
        match = re.search(date_pattern, content)
        
        if match:
            file_date = match.group(1)
            return file_date != self.current_date
        
        return True
    
    def _has_structure_changed(self):
        """Check if project structure has changed significantly"""
        # Simple check - count of main directories
        main_dirs = ['AI_LEARNING_VAULT', 'BhoolaVibes_Tracker', 'outputs', 'storage']
        existing_dirs = [d for d in main_dirs if (self.workspace_path / d).exists()]
        
        # If we have the main structure, consider it stable
        return len(existing_dirs) < len(main_dirs)
    
    def update_master_file(self):
        """Update the master memory file"""
        print(f"🔄 Updating MASTER_AI_MEMORY.md...")
        
        # Read current content
        if self.master_file.exists():
            with open(self.master_file, 'r') as f:
                content = f.read()
        else:
            print("❌ MASTER_AI_MEMORY.md not found!")
            return False
        
        # Update date
        content = re.sub(
            r'\*Auto-updated on: \d{4}-\d{2}-\d{2}\*',
            f'*Auto-updated on: {self.current_date}*',
            content
        )
        
        # Update last modified timestamp
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        content = re.sub(
            r'\*Last modified: .* by .*\*',
            f'*Last modified: {timestamp} by Auto-Updater*',
            content
        )
        
        # Add today's session log if not exists
        session_log = f"\n### Session {self.current_date} (Auto-Update)\n"
        session_log += f"- **AI**: Auto-Updater\n"
        session_log += f"- **Focus**: Automatic data synchronization\n"
        session_log += f"- **Actions**: Updated dates, checked for new files\n"
        session_log += f"- **Status**: System maintaining context automatically\n"
        
        if session_log not in content:
            # Insert before the "Previous Sessions" line
            content = content.replace(
                "### Previous Sessions",
                session_log + "\n### Previous Sessions"
            )
        
        # Write updated content
        with open(self.master_file, 'w') as f:
            f.write(content)
        
        print(f"✅ MASTER_AI_MEMORY.md updated successfully!")
        return True
    
    def get_latest_stats(self):
        """Get latest project statistics"""
        stats = {
            'total_bitworthy_files': 0,
            'latest_file_date': None,
            'project_dirs': 0,
            'last_update': self.current_date
        }
        
        # Count bitworthy files
        bitworthy_path = self.workspace_path / "outputs" / "bitworthy"
        if bitworthy_path.exists():
            bitworthy_files = list(bitworthy_path.glob("*_user_input_bitworthy.txt"))
            stats['total_bitworthy_files'] = len(bitworthy_files)
            
            if bitworthy_files:
                # Get latest file date
                latest_file = max(bitworthy_files, key=lambda x: x.name)
                date_match = re.search(r'(\d{4}-\d{2}-\d{2})', latest_file.name)
                if date_match:
                    stats['latest_file_date'] = date_match.group(1)
        
        # Count main project directories
        main_dirs = ['AI_LEARNING_VAULT', 'BhoolaVibes_Tracker', 'outputs', 'storage', 'modules', 'utils']
        stats['project_dirs'] = len([d for d in main_dirs if (self.workspace_path / d).exists()])
        
        return stats
    
    def run_auto_update(self):
        """Run the auto-update process"""
        print(f"🤖 MASTER AI MEMORY AUTO-UPDATER")
        print(f"📅 Date: {self.current_date}")
        print(f"📁 Workspace: {self.workspace_path}")
        
        # Check for updates
        updates_needed = self.check_for_updates()
        
        if updates_needed:
            print(f"🔍 Updates needed: {', '.join(updates_needed)}")
            success = self.update_master_file()
            
            if success:
                stats = self.get_latest_stats()
                print(f"📊 Current stats:")
                print(f"   - Bitworthy files: {stats['total_bitworthy_files']}")
                print(f"   - Latest data: {stats['latest_file_date']}")
                print(f"   - Project dirs: {stats['project_dirs']}")
                print(f"✅ Auto-update completed successfully!")
            else:
                print(f"❌ Auto-update failed!")
        else:
            print(f"✅ MASTER_AI_MEMORY.md is up to date!")
        
        return True

def main():
    """Run the auto-updater"""
    updater = MasterMemoryUpdater()
    updater.run_auto_update()

if __name__ == "__main__":
    main()
