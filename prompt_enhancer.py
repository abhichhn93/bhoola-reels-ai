"""
Prompt Enhancer - Injects memory context into AI conversations
Works with ChatGPT API, Claude API, and provides context for GitHub Copilot
"""

import requests
import json
from typing import Dict, Any, Optional
from datetime import datetime

class MemoryPromptEnhancer:
    """Enhances prompts with persistent memory context"""
    
    def __init__(self, memory_server_url: str = "http://127.0.0.1:8000"):
        self.memory_server_url = memory_server_url
        
    def get_memory_context(self) -> Dict[str, Any]:
        """Fetch current memory context from middleware"""
        try:
            response = requests.get(f"{self.memory_server_url}/memory/context/full")
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Warning: Could not fetch memory context: {e}")
            return {}
    
    def get_behavioral_reminders(self) -> Dict[str, Any]:
        """Get behavioral reminders for active conversation use"""
        try:
            response = requests.get(f"{self.memory_server_url}/memory/behavioral-reminders")
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Warning: Could not fetch behavioral reminders: {e}")
            return {}
    
    def create_memory_injection(self) -> str:
        """Create memory context text for injection into prompts"""
        context = self.get_memory_context()
        reminders = self.get_behavioral_reminders()
        
        if not context:
            return ""
        
        injection = "## 🧠 ACTIVE MEMORY CONTEXT (Reference During Conversation)\\n\\n"
        
        # Behavioral reminders (most important)
        if reminders.get("communication_rules"):
            injection += "### 🚨 COMMUNICATION RULES (Check Every Response):\\n"
            for rule in reminders["communication_rules"][:3]:  # Top 3
                injection += f"- {rule['rule']}\\n"
            injection += "\\n"
        
        if reminders.get("avoid_these_mistakes"):
            injection += "### ❌ AVOID THESE MISTAKES (Recently Repeated):\\n"
            for mistake in reminders["avoid_these_mistakes"][:3]:  # Top 3
                injection += f"- {mistake['correction']}\\n"
            injection += "\\n"
        
        # Current project context
        if context.get("current_project"):
            project = context["current_project"]
            injection += f"### 📁 CURRENT PROJECT: {project['name']}\\n"
            injection += f"Status: {project['status']}\\n"
            injection += f"Context: {project['context']}\\n\\n"
        
        # Key preferences
        if context.get("preferences"):
            prefs = context["preferences"]
            injection += "### ⚙️ KEY PREFERENCES:\\n"
            for key, value in prefs.items():
                if any(important in key for important in ["communication", "memory", "assumption"]):
                    injection += f"- {key}: {value}\\n"
            injection += "\\n"
        
        injection += f"*Memory updated: {context.get('generated_at', 'unknown')}*\\n"
        injection += "---\\n\\n"
        
        return injection
    
    def enhance_prompt(self, original_prompt: str, include_memory: bool = True) -> str:
        """Add memory context to a prompt"""
        if not include_memory:
            return original_prompt
            
        memory_injection = self.create_memory_injection()
        enhanced_prompt = memory_injection + original_prompt
        
        return enhanced_prompt
    
    def create_copilot_context_file(self, filename: str = "current_context.md"):
        """Create a context file that GitHub Copilot can read"""
        context = self.get_memory_context()
        reminders = self.get_behavioral_reminders()
        
        with open(filename, 'w') as f:
            f.write("# Current AI Memory Context\\n")
            f.write(f"*Generated: {datetime.now().isoformat()}*\\n\\n")
            
            if reminders.get("communication_rules"):
                f.write("## 🚨 COMMUNICATION RULES\\n")
                for rule in reminders["communication_rules"]:
                    f.write(f"- **{rule['rule']}**\\n")
                    if rule.get('context'):
                        f.write(f"  - Context: {rule['context']}\\n")
                f.write("\\n")
            
            if reminders.get("avoid_these_mistakes"):
                f.write("## ❌ AVOID THESE MISTAKES\\n")
                for mistake in reminders["avoid_these_mistakes"]:
                    f.write(f"- **{mistake['correction']}**\\n")
                    if mistake.get('context'):
                        f.write(f"  - Context: {mistake['context']}\\n")
                f.write("\\n")
            
            if context.get("current_project"):
                project = context["current_project"]
                f.write(f"## 📁 CURRENT PROJECT: {project['name']}\\n")
                f.write(f"- **Status:** {project['status']}\\n")
                f.write(f"- **Context:** {project['context']}\\n\\n")
            
            if context.get("preferences"):
                f.write("## ⚙️ USER PREFERENCES\\n")
                prefs = context["preferences"]
                for category in ["communication", "memory", "humor", "project"]:
                    category_prefs = {k: v for k, v in prefs.items() if k.startswith(category)}
                    if category_prefs:
                        f.write(f"### {category.title()}\\n")
                        for key, value in category_prefs.items():
                            f.write(f"- **{key}:** {value}\\n")
                        f.write("\\n")
        
        print(f"✅ Context file created: {filename}")

def log_mistake_to_memory(mistake_type: str, description: str, correction: str, context: str = ""):
    """Log a mistake to the memory system"""
    try:
        response = requests.post("http://127.0.0.1:8000/memory/log/mistake", 
                               json={
                                   "mistake_type": mistake_type,
                                   "description": description, 
                                   "correction": correction,
                                   "context": context
                               })
        response.raise_for_status()
        print(f"✅ Mistake logged: {mistake_type}")
    except Exception as e:
        print(f"❌ Failed to log mistake: {e}")

def log_conversation_summary(ai_platform: str, summary: str, **kwargs):
    """Log conversation summary to memory"""
    try:
        data = {
            "ai_platform": ai_platform,
            "conversation_summary": summary,
            **kwargs
        }
        response = requests.post("http://127.0.0.1:8000/memory/log/conversation", json=data)
        response.raise_for_status()
        print(f"✅ Conversation logged for {ai_platform}")
    except Exception as e:
        print(f"❌ Failed to log conversation: {e}")

# Example usage functions
if __name__ == "__main__":
    enhancer = MemoryPromptEnhancer()
    
    # Create context file for Copilot
    enhancer.create_copilot_context_file("github_copilot_context.md")
    
    # Example enhanced prompt
    original = "Help me implement the audio analyzer"
    enhanced = enhancer.enhance_prompt(original)
    print("Enhanced prompt:")
    print(enhanced)
    
    # Example mistake logging
    log_mistake_to_memory(
        "assumption", 
        "Assumed user wanted to work on audio_analyzer.py because file was open",
        "Wait for user to specify what they want to work on",
        "July 16 2025 - audio_analyzer.py incident"
    )
