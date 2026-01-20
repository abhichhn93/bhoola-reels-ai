#!/usr/bin/env python3
"""
AI SESSION STARTUP SCRIPT
Automatically loads context from MASTER_AI_MEMORY.md for any AI session
"""

import os
import sys
from pathlib import Path
import datetime

class AIContextLoader:
    def __init__(self, workspace_path="/Users/abhichauhan/Desktop/BhoolaReelsAI"):
        self.workspace_path = Path(workspace_path)
        self.master_file = self.workspace_path / "MASTER_AI_MEMORY.md"
        self.current_date = datetime.datetime.now().strftime("%Y-%m-%d")
        
    def load_context(self):
        """Load essential context for AI session"""
        if not self.master_file.exists():
            return {
                'status': 'error',
                'message': 'MASTER_AI_MEMORY.md not found!',
                'context': {}
            }
        
        try:
            with open(self.master_file, 'r') as f:
                content = f.read()
            
            context = self._extract_key_info(content)
            context['status'] = 'success'
            context['loaded_at'] = datetime.datetime.now().isoformat()
            
            return context
            
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Error reading master file: {str(e)}',
                'context': {}
            }
    
    def _extract_key_info(self, content):
        """Extract key information from master file"""
        context = {
            'project_name': 'BhoolaReelsAI',
            'current_date': self.current_date,
            'workspace_path': str(self.workspace_path),
            'user_name': 'Abhichauhan'
        }
        
        # Extract sections
        sections = {
            'current_status': self._extract_section(content, '## 🚀 CURRENT PROJECT STATUS'),
            'critical_info': self._extract_section(content, '## 🎯 CRITICAL INFO'),
            'ai_patterns': self._extract_section(content, '## 🧠 AI LEARNING PATTERNS'),
            'technical_config': self._extract_section(content, '## 🛠 TECHNICAL CONFIGURATION'),
            'reminders': self._extract_section(content, '## 🔐 CRITICAL REMINDERS FOR AI')
        }
        
        context.update(sections)
        return context
    
    def _extract_section(self, content, section_header):
        """Extract content of a specific section"""
        try:
            start_idx = content.find(section_header)
            if start_idx == -1:
                return "Section not found"
            
            # Find next section or end of file
            next_section_idx = content.find('\n## ', start_idx + 1)
            if next_section_idx == -1:
                section_content = content[start_idx:]
            else:
                section_content = content[start_idx:next_section_idx]
            
            return section_content.strip()
            
        except Exception:
            return "Error extracting section"
    
    def print_context_summary(self, context):
        """Print a concise summary for AI session startup"""
        if context['status'] != 'success':
            print(f"❌ Context loading failed: {context['message']}")
            return
        
        print("🤖 AI SESSION CONTEXT LOADED")
        print("=" * 50)
        print(f"📅 Date: {context['current_date']}")
        print(f"👤 User: {context['user_name']}")
        print(f"📁 Project: {context['project_name']}")
        print(f"🏠 Workspace: {context['workspace_path']}")
        print()
        
        # Extract key points from critical info
        if 'critical_info' in context:
            critical = context['critical_info']
            if 'Key Frustration' in critical:
                print("⚠️  USER FRUSTRATION:")
                # Extract frustration point
                lines = critical.split('\n')
                for line in lines:
                    if 'Key Frustration' in line:
                        print(f"   {line.split(':', 1)[1].strip()}")
                        break
        
        print()
        print("🎯 CURRENT FOCUS:")
        if 'current_status' in context:
            status = context['current_status']
            if '### 🔧 ACTIVE DEVELOPMENT' in status:
                lines = status.split('\n')
                for i, line in enumerate(lines):
                    if '### 🔧 ACTIVE DEVELOPMENT' in line:
                        # Get next few lines
                        for j in range(i+1, min(i+4, len(lines))):
                            if lines[j].strip() and not lines[j].startswith('###'):
                                print(f"   {lines[j].strip()}")
        
        print()
        print("📋 CRITICAL REMINDERS:")
        if 'reminders' in context:
            reminders = context['reminders']
            if '### Always Remember' in reminders:
                lines = reminders.split('\n')
                for line in lines:
                    if line.strip().startswith('1.') or line.strip().startswith('2.'):
                        print(f"   {line.strip()}")
        
        print()
        print("✅ Context loaded. Ready to continue work!")
        print("=" * 50)
    
    def run_startup(self):
        """Run the complete startup process"""
        context = self.load_context()
        self.print_context_summary(context)
        return context

def main():
    """Main startup function"""
    loader = AIContextLoader()
    return loader.run_startup()

if __name__ == "__main__":
    main()
