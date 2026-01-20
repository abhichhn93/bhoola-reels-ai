#!/usr/bin/env python3
"""
USER FORGETFULNESS DETECTOR
Detects when Abhichauhan has forgotten about the AI memory system
and helps remind him about it
"""

import re
from pathlib import Path

class UserForgetfulnessDetector:
    def __init__(self):
        self.user_forgetfulness_patterns = [
            # Direct forgetfulness indicators
            r"i\s*(?:have\s*)?forgot(?:ten)?.*(?:what|about)",
            r"i\s*don't\s*remember.*(?:what|that|this)",
            r"what\s*was\s*that.*(?:thing|system|file)",
            r"remind\s*me.*(?:what|about|that)",
            r"i\s*forgot.*(?:about|that|this)",
            
            # Vague references to memory system
            r"(?:some|that)\s*(?:ai|memory|system).*(?:thing|stuff)",
            r"you\s*(?:had|made|created).*(?:something|system)",
            r"(?:yesterday|before).*(?:we|you).*(?:made|created|built)",
            r"there\s*was\s*(?:some|a|that).*(?:system|thing|file)",
            r"i\s*think.*(?:you|we).*(?:made|created|built)",
            
            # Memory system keywords used vaguely
            r"master.*(?:memory|ai|system)",
            r"(?:load|context).*(?:thing|stuff|system)",
            r"global.*(?:memory|system|thing)",
            r"detect.*(?:memory|ai|system)",
            
            # Starting fresh indicators (forgetting context)
            r"(?:start|begin).*(?:fresh|over|again)",
            r"i\s*don't\s*know.*(?:where|what|how)",
            r"explain.*(?:again|from\s*beginning)",
            r"(?:what|how).*(?:is|was).*(?:this|that).*(?:project|system)",
            
            # Confusion about project state
            r"(?:where|what).*(?:are|is).*(?:we|i).*(?:working|doing)",
            r"(?:what|which).*(?:files|directory|project)",
            r"i'm\s*(?:lost|confused|not\s*sure)",
        ]
        
        self.memory_system_keywords = [
            "MASTER_AI_MEMORY.md",
            "load_context.py",
            "load_ai_memory",
            "global memory",
            "portable memory",
            "detect_ai_memory_anywhere.py",
            ".abhichauhan_ai_memory"
        ]
    
    def detect_user_forgetfulness(self, user_input):
        """Detect if user has forgotten about the memory system"""
        user_input_lower = user_input.lower()
        
        # Check for direct forgetfulness patterns
        forgetfulness_score = 0
        matched_patterns = []
        
        for pattern in self.user_forgetfulness_patterns:
            if re.search(pattern, user_input_lower):
                forgetfulness_score += 1
                matched_patterns.append(pattern)
        
        # Check if user mentions memory system vaguely
        vague_memory_mention = False
        for keyword in self.memory_system_keywords:
            if keyword.lower() in user_input_lower:
                vague_memory_mention = True
                forgetfulness_score += 0.5  # Less weight for vague mentions
        
        # Determine if user likely forgot
        forgot_memory_system = forgetfulness_score >= 1
        
        return {
            'forgot_memory_system': forgot_memory_system,
            'confidence_score': forgetfulness_score,
            'matched_patterns': matched_patterns,
            'vague_memory_mention': vague_memory_mention,
            'suggestion': self._get_reminder_suggestion(forgetfulness_score)
        }
    
    def _get_reminder_suggestion(self, score):
        """Get appropriate reminder based on forgetfulness score"""
        if score >= 2:
            return "STRONG_REMINDER_NEEDED"
        elif score >= 1:
            return "GENTLE_REMINDER_NEEDED"
        elif score >= 0.5:
            return "CONTEXT_CLARIFICATION"
        else:
            return "NO_REMINDER_NEEDED"
    
    def generate_reminder_message(self, detection_result):
        """Generate appropriate reminder message for the user"""
        suggestion = detection_result['suggestion']
        
        if suggestion == "STRONG_REMINDER_NEEDED":
            return """
🧠 **AI MEMORY SYSTEM REMINDER**

Hey Abhichauhan! It looks like you might have forgotten about the **AI Memory System** we built yesterday.

📋 **Quick Recap:**
- We created a **MASTER_AI_MEMORY.md** file that stores all project context
- Built a **global system** that works from ANY directory
- You can run `load_ai_memory` from anywhere to restore full context
- The system prevents you from having to re-explain everything

🎯 **Current Project**: BhoolaReelsAI (Instagram/Telegram analysis)
📁 **Location**: Works from any directory now!

Would you like me to load the full context for you?
"""
        
        elif suggestion == "GENTLE_REMINDER_NEEDED":
            return """
💡 **Quick Context Reminder**

I notice you might be looking for our project context. We have a **memory system** that automatically loads all the details about BhoolaReelsAI.

Run: `load_ai_memory` to get full project context instantly!
"""
        
        elif suggestion == "CONTEXT_CLARIFICATION":
            return """
🔍 **Context Available**

I have access to our **AI memory system** with full project details. Would you like me to load the complete context for BhoolaReelsAI?
"""
        
        else:
            return None
    
    def should_auto_load_memory(self, detection_result):
        """Determine if memory should be auto-loaded"""
        return detection_result['suggestion'] in ["STRONG_REMINDER_NEEDED", "GENTLE_REMINDER_NEEDED"]

def main():
    """Test the forgetfulness detector"""
    detector = UserForgetfulnessDetector()
    
    # Test cases
    test_inputs = [
        "I forgot what we were working on",
        "What was that system you made?",
        "Remind me about that AI thing",
        "I don't remember what files we have",
        "There was some memory system or something",
        "Let's work on the Instagram project",  # Should not trigger
    ]
    
    for test_input in test_inputs:
        result = detector.detect_user_forgetfulness(test_input)
        print(f"\nInput: '{test_input}'")
        print(f"Forgot system: {result['forgot_memory_system']}")
        print(f"Score: {result['confidence_score']}")
        print(f"Suggestion: {result['suggestion']}")
        
        reminder = detector.generate_reminder_message(result)
        if reminder:
            print(f"Reminder: {reminder[:100]}...")

if __name__ == "__main__":
    main()
