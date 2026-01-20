"""
Mistake Logger - Detects and logs AI behavioral mistakes in real-time
Monitors responses for patterns that violate documented preferences
"""

import re
import json
from typing import Dict, List, Any
from datetime import datetime
import requests

class MistakeDetector:
    """Detects common AI mistakes in responses"""
    
    def __init__(self, memory_server_url: str = "http://127.0.0.1:8000"):
        self.memory_server_url = memory_server_url
        self.mistake_patterns = self._load_mistake_patterns()
    
    def _load_mistake_patterns(self) -> Dict[str, List[Dict]]:
        """Load mistake detection patterns"""
        return {
            "assumption_mistakes": [
                {
                    "pattern": r"(let me|i'll|should we).*(build|implement|create).*(audio|analyzer)",
                    "description": "Assuming user wants to work on specific file",
                    "correction": "Ask what user wants to work on instead of assuming"
                },
                {
                    "pattern": r"since you have.*open|based on.*file.*open",
                    "description": "Making assumptions based on open files",
                    "correction": "Don't assume intent from open files"
                }
            ],
            "search_mistakes": [
                {
                    "pattern": r"from our conversation on.*july.*\d+|we discussed.*july.*\d+",
                    "description": "Referencing wrong conversation source",
                    "correction": "Only reference GitHub Copilot conversations, not ChatGPT logs"
                },
                {
                    "pattern": r"searching.*files|found.*conversation.*in.*outputs",
                    "description": "Searching wrong sources for conversation history",
                    "correction": "Search only GitHub Copilot conversation logs"
                }
            ],
            "communication_mistakes": [
                {
                    "pattern": r"(first|second|third|1\.|2\.|3\.).*let me know",
                    "description": "Being too technical/structured",
                    "correction": "Use natural conversation flow instead of numbered lists"
                },
                {
                    "pattern": r"do you want me to|would you like me to|should i",
                    "description": "Interrupting user explanation",
                    "correction": "Let user finish explaining before asking questions"
                }
            ],
            "memory_mistakes": [
                {
                    "pattern": r"i don't remember|i forgot|not sure what we discussed",
                    "description": "Admitting memory loss during conversation",
                    "correction": "Reference memory files during conversation, not just at start"
                }
            ]
        }
    
    def analyze_response(self, response_text: str, context: str = "") -> List[Dict]:
        """Analyze AI response for mistakes"""
        detected_mistakes = []
        
        for mistake_type, patterns in self.mistake_patterns.items():
            for pattern_data in patterns:
                pattern = pattern_data["pattern"]
                if re.search(pattern, response_text, re.IGNORECASE):
                    mistake = {
                        "mistake_type": mistake_type,
                        "description": pattern_data["description"],
                        "correction": pattern_data["correction"],
                        "matched_text": self._extract_match(response_text, pattern),
                        "context": context,
                        "timestamp": datetime.now().isoformat()
                    }
                    detected_mistakes.append(mistake)
        
        return detected_mistakes
    
    def _extract_match(self, text: str, pattern: str) -> str:
        """Extract the matched text portion"""
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(0)[:100]  # Limit to 100 chars
        return ""
    
    def log_mistakes(self, mistakes: List[Dict]):
        """Log detected mistakes to memory system"""
        for mistake in mistakes:
            try:
                response = requests.post(
                    f"{self.memory_server_url}/memory/log/mistake",
                    json={
                        "mistake_type": mistake["mistake_type"],
                        "description": mistake["description"],
                        "correction": mistake["correction"],
                        "context": f"{mistake['context']} | Matched: {mistake['matched_text']}"
                    }
                )
                response.raise_for_status()
                print(f"🚨 Logged mistake: {mistake['mistake_type']}")
            except Exception as e:
                print(f"❌ Failed to log mistake: {e}")
    
    def check_and_log_response(self, ai_response: str, context: str = ""):
        """Complete pipeline: detect and log mistakes in one call"""
        mistakes = self.analyze_response(ai_response, context)
        if mistakes:
            print(f"🔍 Detected {len(mistakes)} mistake(s) in response")
            self.log_mistakes(mistakes)
            return mistakes
        return []

class ConversationLogger:
    """Logs conversation summaries and patterns"""
    
    def __init__(self, memory_server_url: str = "http://127.0.0.1:8000"):
        self.memory_server_url = memory_server_url
    
    def log_session_summary(self, ai_platform: str, summary_data: Dict):
        """Log end-of-session summary"""
        try:
            response = requests.post(
                f"{self.memory_server_url}/memory/log/conversation",
                json={
                    "ai_platform": ai_platform,
                    "conversation_summary": summary_data.get("summary", ""),
                    "key_decisions": summary_data.get("decisions", ""),
                    "learned_patterns": summary_data.get("patterns", ""),
                    "mistakes_made": summary_data.get("mistakes", ""),
                    "success_moments": summary_data.get("successes", "")
                }
            )
            response.raise_for_status()
            print(f"✅ Session logged for {ai_platform}")
        except Exception as e:
            print(f"❌ Failed to log session: {e}")

# Helper functions for easy integration

def quick_mistake_check(ai_response: str, context: str = ""):
    """Quick function to check a response for mistakes"""
    detector = MistakeDetector()
    return detector.check_and_log_response(ai_response, context)

def log_manual_mistake(mistake_type: str, description: str, correction: str, context: str = ""):
    """Manually log a mistake"""
    try:
        response = requests.post(
            "http://127.0.0.1:8000/memory/log/mistake",
            json={
                "mistake_type": mistake_type,
                "description": description,
                "correction": correction,
                "context": context
            }
        )
        response.raise_for_status()
        print(f"✅ Manual mistake logged: {mistake_type}")
    except Exception as e:
        print(f"❌ Failed to log manual mistake: {e}")

# Example usage and testing
if __name__ == "__main__":
    detector = MistakeDetector()
    
    # Test responses
    test_responses = [
        "Let me implement the audio analyzer since you have that file open.",
        "From our conversation on July 12, we discussed Instagram categories.",
        "First, let me know what you want to work on. Second, I'll help implement it.",
        "I don't remember what we discussed yesterday about the categories."
    ]
    
    print("Testing mistake detection:")
    for i, response in enumerate(test_responses):
        print(f"\\nTest {i+1}: {response}")
        mistakes = detector.analyze_response(response, f"Test response {i+1}")
        for mistake in mistakes:
            print(f"  🚨 {mistake['mistake_type']}: {mistake['description']}")
    
    # Example of logging conversation summary
    logger = ConversationLogger()
    logger.log_session_summary("github_copilot", {
        "summary": "Worked on building persistent AI memory system",
        "decisions": "Implemented middleware, enhancer, and mistake detection",
        "patterns": "User prefers concrete implementation over theoretical discussion",
        "mistakes": "Initially assumed work on audio analyzer",
        "successes": "Built comprehensive memory system architecture"
    })
