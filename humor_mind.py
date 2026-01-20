"""
Enhanced BhoolamMind v1.5 - Social Network Humor Intelligence System
Integrates with existing memory system and BhoolaVibes_Tracker
"""

import sqlite3
import json
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from pathlib import Path
import numpy as np
from dataclasses import dataclass
import asyncio

@dataclass
class HumorVector:
    """Represents a humor analysis vector"""
    content_id: str
    content_text: str
    platform: str
    humor_type: str
    cultural_context: str
    relationship_appropriateness: float
    social_impact_score: float
    engagement_metrics: Dict
    content_url: str = ""
    cultural_markers: List[str] = None
    language_mix: str = "hinglish"
    target_audience: List[str] = None
    timestamp: datetime = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        if self.cultural_markers is None:
            self.cultural_markers = []
        if self.target_audience is None:
            self.target_audience = ["all"]

@dataclass
class SocialInteraction:
    """Represents a social interaction event"""
    interaction_id: str
    friend_id: str
    content_id: str
    interaction_type: str  # like, comment, share, view
    response_sentiment: float
    cultural_context: str
    timestamp: datetime

class EnhancedBhoolamindDB:
    """Enhanced database with social network humor intelligence"""
    
    def __init__(self, db_path: str = "memory_db.sqlite"):
        self.db_path = db_path
        self.logger = logging.getLogger(__name__)
        self._ensure_enhanced_schema()
    
    def _ensure_enhanced_schema(self):
        """Ensure all enhanced tables exist"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Enhanced friend categories table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS friend_categories (
            friend_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,  -- close_friend, family, colleague, acquaintance
            humor_tolerance REAL DEFAULT 0.5,  -- 0-1 scale
            cultural_context TEXT,
            relationship_depth INTEGER DEFAULT 1,  -- 1-5 scale
            communication_style TEXT,
            last_interaction TIMESTAMP,
            humor_feedback_history TEXT,  -- JSON of humor responses
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)
        
        # Social interactions tracking
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS social_interactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            interaction_id TEXT UNIQUE NOT NULL,
            friend_id TEXT NOT NULL,
            content_id TEXT,
            platform TEXT NOT NULL,  -- instagram, telegram, whatsapp
            interaction_type TEXT NOT NULL,  -- like, comment, share, view, dm
            content_type TEXT,  -- reel, story, post, message
            response_sentiment REAL,  -- -1 to 1
            response_text TEXT,
            cultural_context TEXT,
            safety_score REAL,  -- 0-1, appropriateness score
            humor_effectiveness REAL,  -- 0-1, how well humor landed
            engagement_level INTEGER,  -- 1-5
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (friend_id) REFERENCES friend_categories (friend_id)
        )
        """)
        
        # Humor vectors for content analysis
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS humor_vectors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content_id TEXT UNIQUE NOT NULL,
            content_text TEXT,
            content_url TEXT,
            platform TEXT NOT NULL,
            humor_type TEXT NOT NULL,  -- self_deprecating, observational, wordplay, etc
            cultural_markers TEXT,  -- JSON array of cultural references
            language_mix TEXT,  -- hindi, english, hinglish
            target_audience TEXT,  -- JSON array of friend categories
            appropriateness_matrix TEXT,  -- JSON of safety scores per relationship type
            humor_intensity REAL,  -- 0-1 scale
            social_risk_score REAL,  -- 0-1 scale, higher = more risky
            predicted_reactions TEXT,  -- JSON of predicted friend reactions
            actual_performance TEXT,  -- JSON of actual engagement data
            learning_score REAL,  -- how much this taught us
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)
        
        # Daily humor insights and patterns
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS humor_insights (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date DATE UNIQUE NOT NULL,
            total_interactions INTEGER DEFAULT 0,
            positive_responses INTEGER DEFAULT 0,
            negative_responses INTEGER DEFAULT 0,
            best_humor_type TEXT,
            worst_humor_type TEXT,
            cultural_context_success TEXT,  -- JSON
            relationship_appropriateness_avg REAL,
            social_risk_taken REAL,
            learning_points TEXT,  -- JSON array
            improvement_suggestions TEXT,  -- JSON array
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)
        
        # Enhanced content classification
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS content_analysis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content_id TEXT UNIQUE NOT NULL,
            platform TEXT NOT NULL,
            content_type TEXT NOT NULL,
            raw_content TEXT,
            processed_content TEXT,
            humor_elements TEXT,  -- JSON array
            cultural_elements TEXT,  -- JSON array
            language_analysis TEXT,  -- JSON
            sentiment_score REAL,
            virality_potential REAL,
            safety_flags TEXT,  -- JSON array
            target_demographics TEXT,  -- JSON
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)
        
        conn.commit()
        conn.close()
        self.logger.info("Enhanced schema initialized successfully")
    
    def add_friend(self, friend_id: str, name: str, category: str, 
                   cultural_context: str = "indian_urban", humor_tolerance: float = 0.5):
        """Add or update a friend with humor preferences"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
        INSERT OR REPLACE INTO friend_categories 
        (friend_id, name, category, humor_tolerance, cultural_context, updated_at)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (friend_id, name, category, humor_tolerance, cultural_context, datetime.now()))
        
        conn.commit()
        conn.close()
        self.logger.info(f"Added/updated friend: {name} ({category})")
    
    def log_social_interaction(self, interaction: SocialInteraction):
        """Log a social interaction with humor analysis"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
        INSERT INTO social_interactions 
        (interaction_id, friend_id, content_id, platform, interaction_type, 
         response_sentiment, cultural_context, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            interaction.interaction_id, interaction.friend_id, interaction.content_id,
            "instagram", interaction.interaction_type, interaction.response_sentiment,
            interaction.cultural_context, interaction.timestamp
        ))
        
        conn.commit()
        conn.close()
        self.logger.info(f"Logged interaction: {interaction.interaction_type} from {interaction.friend_id}")
    
    def add_humor_vector(self, vector: HumorVector):
        """Add humor analysis vector for content"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
        INSERT OR REPLACE INTO humor_vectors 
        (content_id, content_text, content_url, platform, humor_type, 
         cultural_markers, language_mix, target_audience, appropriateness_matrix, 
         humor_intensity, social_risk_score, predicted_reactions)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            vector.content_id, 
            vector.content_text,
            vector.content_url,
            vector.platform,
            vector.humor_type, 
            json.dumps(vector.cultural_markers),
            vector.language_mix,
            json.dumps(vector.target_audience),
            json.dumps({"safe": vector.relationship_appropriateness}),
            vector.social_impact_score, 
            0.3,  # default risk
            json.dumps(vector.engagement_metrics)
        ))
        
        conn.commit()
        conn.close()
        self.logger.info(f"Added humor vector for content: {vector.content_id}")
    
    def get_friend_humor_profile(self, friend_id: str) -> Optional[Dict]:
        """Get comprehensive humor profile for a friend"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get friend details
        cursor.execute("""
        SELECT * FROM friend_categories WHERE friend_id = ?
        """, (friend_id,))
        friend_data = cursor.fetchone()
        
        if not friend_data:
            return None
        
        # Get interaction history
        cursor.execute("""
        SELECT interaction_type, response_sentiment, humor_effectiveness, 
               engagement_level, timestamp
        FROM social_interactions 
        WHERE friend_id = ? 
        ORDER BY timestamp DESC LIMIT 20
        """, (friend_id,))
        interactions = cursor.fetchall()
        
        conn.close()
        
        return {
            "friend_details": friend_data,
            "recent_interactions": interactions,
            "humor_compatibility": self._calculate_humor_compatibility(interactions),
            "recommended_approach": self._get_humor_recommendations(friend_data, interactions)
        }
    
    def get_daily_humor_insights(self, date: str = None) -> Dict:
        """Get humor insights for a specific date or today"""
        if not date:
            date = datetime.now().strftime("%Y-%m-%d")
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get interactions for the day
        cursor.execute("""
        SELECT COUNT(*), AVG(response_sentiment), AVG(humor_effectiveness)
        FROM social_interactions 
        WHERE DATE(timestamp) = ?
        """, (date,))
        stats = cursor.fetchone()
        
        # Get best performing humor types
        cursor.execute("""
        SELECT h.humor_type, AVG(si.humor_effectiveness), COUNT(*)
        FROM humor_vectors h
        JOIN social_interactions si ON h.content_id = si.content_id
        WHERE DATE(si.timestamp) = ?
        GROUP BY h.humor_type
        ORDER BY AVG(si.humor_effectiveness) DESC
        """, (date,))
        humor_performance = cursor.fetchall()
        
        conn.close()
        
        return {
            "date": date,
            "total_interactions": stats[0] or 0,
            "avg_sentiment": stats[1] or 0,
            "avg_humor_effectiveness": stats[2] or 0,
            "best_humor_types": humor_performance[:3],
            "insights": self._generate_daily_insights(stats, humor_performance)
        }
    
    def _calculate_humor_compatibility(self, interactions: List) -> float:
        """Calculate humor compatibility score based on interaction history"""
        if not interactions:
            return 0.5
        
        positive_count = sum(1 for i in interactions if i[1] and i[1] > 0.3)
        total_count = len(interactions)
        
        return positive_count / total_count if total_count > 0 else 0.5
    
    def _get_humor_recommendations(self, friend_data, interactions: List) -> Dict:
        """Generate humor recommendations for a specific friend"""
        compatibility = self._calculate_humor_compatibility(interactions)
        
        recommendations = {
            "approach": "safe" if compatibility < 0.4 else "moderate" if compatibility < 0.7 else "bold",
            "avoid": [],
            "prefer": [],
            "cultural_context": friend_data[4] if friend_data else "neutral"
        }
        
        if compatibility < 0.4:
            recommendations["avoid"] = ["dark_humor", "controversial", "personal_jokes"]
            recommendations["prefer"] = ["observational", "light_hearted", "universal"]
        elif compatibility < 0.7:
            recommendations["prefer"] = ["wordplay", "situational", "self_deprecating"]
        else:
            recommendations["prefer"] = ["edgy", "personal", "cultural_references"]
        
        return recommendations
    
    def _generate_daily_insights(self, stats, humor_performance) -> List[str]:
        """Generate actionable insights from daily humor data"""
        insights = []
        
        if stats[1] and stats[1] < 0.3:
            insights.append("Low sentiment today - consider lighter humor tomorrow")
        
        if humor_performance:
            best_type = humor_performance[0][0]
            insights.append(f"'{best_type}' humor worked best today - use more")
        
        if stats[0] and stats[0] < 5:
            insights.append("Low engagement today - try more interactive content")
        
        return insights

class SocialHumorAnalyzer:
    """Analyzes social interactions for humor effectiveness"""
    
    def __init__(self, db: EnhancedBhoolamindDB):
        self.db = db
        self.logger = logging.getLogger(__name__)
    
    def analyze_content_humor(self, content: str, platform: str) -> HumorVector:
        """Analyze content for humor elements and social appropriateness"""
        content_id = f"{platform}_{datetime.now().timestamp()}"
        
        # Basic humor type detection (can be enhanced with NLP)
        humor_type = self._detect_humor_type(content)
        cultural_context = self._detect_cultural_context(content)
        appropriateness = self._calculate_appropriateness(content, humor_type)
        social_impact = self._predict_social_impact(content, humor_type)
        
        return HumorVector(
            content_id=content_id,
            content_text=content,
            platform=platform,
            humor_type=humor_type,
            cultural_context=cultural_context,
            relationship_appropriateness=appropriateness,
            social_impact_score=social_impact,
            engagement_metrics={"predicted_likes": 10, "predicted_comments": 2},
            cultural_markers=[cultural_context],
            language_mix="hinglish" if "indian" in cultural_context else "english",
            target_audience=["all"]
        )
    
    def _detect_humor_type(self, content: str) -> str:
        """Detect primary humor type in content"""
        content_lower = content.lower()
        
        # Self-deprecating keywords
        if any(word in content_lower for word in ["me", "myself", "i am", "mera", "main"]):
            return "self_deprecating"
        
        # Observational humor
        if any(word in content_lower for word in ["why", "how", "when", "kya", "kaise"]):
            return "observational"
        
        # Wordplay/puns
        if any(char in content for char in ["😄", "😂", "🤣"]) or "pun" in content_lower:
            return "wordplay"
        
        # Cultural references
        if any(word in content_lower for word in ["bollywood", "cricket", "chai", "traffic"]):
            return "cultural_reference"
        
        return "general"
    
    def _detect_cultural_context(self, content: str) -> str:
        """Detect cultural context markers"""
        content_lower = content.lower()
        
        # Hindi/Indian context
        hindi_words = ["bhai", "yaar", "kya", "hai", "aur", "toh", "matlab", "areh"]
        if any(word in content_lower for word in hindi_words):
            return "indian_urban"
        
        # Professional context
        if any(word in content_lower for word in ["office", "meeting", "work", "boss"]):
            return "professional"
        
        return "universal"
    
    def _calculate_appropriateness(self, content: str, humor_type: str) -> float:
        """Calculate relationship appropriateness score"""
        # Base scores for different humor types
        appropriateness_map = {
            "self_deprecating": 0.9,
            "observational": 0.8,
            "wordplay": 0.9,
            "cultural_reference": 0.7,
            "general": 0.8
        }
        
        base_score = appropriateness_map.get(humor_type, 0.6)
        
        # Reduce score for potentially offensive content
        content_lower = content.lower()
        offensive_indicators = ["stupid", "ugly", "hate", "kill", "die"]
        
        for indicator in offensive_indicators:
            if indicator in content_lower:
                base_score *= 0.7
                break
        
        return min(base_score, 1.0)
    
    def _predict_social_impact(self, content: str, humor_type: str) -> float:
        """Predict social impact score"""
        # Length factor
        length_factor = min(len(content) / 100, 1.0)  # Optimal around 100 chars
        
        # Humor type impact
        impact_map = {
            "wordplay": 0.8,
            "observational": 0.9,
            "cultural_reference": 0.7,
            "self_deprecating": 0.6
        }
        
        humor_impact = impact_map.get(humor_type, 0.5)
        
        return (length_factor + humor_impact) / 2

class SafetyFilter:
    """Filters content for relationship and cultural safety"""
    
    def __init__(self, db: EnhancedBhoolamindDB):
        self.db = db
        self.logger = logging.getLogger(__name__)
    
    def evaluate_content_safety(self, content: str, target_friends: List[str]) -> Dict:
        """Evaluate content safety for specific friends"""
        safety_report = {
            "overall_safe": True,
            "safe_for": [],
            "risky_for": [],
            "warnings": [],
            "suggestions": []
        }
        
        for friend_id in target_friends:
            friend_profile = self.db.get_friend_humor_profile(friend_id)
            if not friend_profile:
                continue
            
            friend_data = friend_profile["friend_details"]
            humor_tolerance = friend_data[3] if friend_data else 0.5
            
            content_risk = self._assess_content_risk(content, friend_data)
            
            if content_risk <= humor_tolerance:
                safety_report["safe_for"].append(friend_id)
            else:
                safety_report["risky_for"].append(friend_id)
                safety_report["overall_safe"] = False
                safety_report["warnings"].append(
                    f"May be inappropriate for {friend_data[1]} ({friend_data[2]})"
                )
        
        if safety_report["risky_for"]:
            safety_report["suggestions"] = self._generate_safety_suggestions(content)
        
        return safety_report
    
    def _assess_content_risk(self, content: str, friend_data) -> float:
        """Assess risk level of content for specific friend"""
        base_risk = 0.3  # Base risk for any humor
        
        content_lower = content.lower()
        friend_category = friend_data[2] if friend_data else "acquaintance"
        
        # Increase risk for different friend categories
        if friend_category == "family":
            base_risk += 0.2
        elif friend_category == "colleague":
            base_risk += 0.3
        
        # Content-based risk factors
        risky_elements = [
            ("political", 0.4, ["modi", "congress", "bjp", "election"]),
            ("religious", 0.5, ["god", "allah", "temple", "church"]),
            ("sexual", 0.6, ["sexy", "hot", "romantic", "kiss"]),
            ("dark", 0.3, ["death", "suicide", "depression", "dark"])
        ]
        
        for risk_type, risk_weight, keywords in risky_elements:
            if any(keyword in content_lower for keyword in keywords):
                base_risk += risk_weight
                break
        
        return min(base_risk, 1.0)
    
    def _generate_safety_suggestions(self, content: str) -> List[str]:
        """Generate suggestions to make content safer"""
        suggestions = []
        
        content_lower = content.lower()
        
        if any(word in content_lower for word in ["stupid", "idiot", "dumb"]):
            suggestions.append("Consider softer self-deprecating language")
        
        if len(content) > 150:
            suggestions.append("Shorter content often performs better")
        
        if not any(emoji in content for emoji in ["😄", "😅", "😂", "🤣"]):
            suggestions.append("Add emojis to clearly indicate humor")
        
        return suggestions

class TelegramHumorBot:
    """Enhanced Telegram bot with humor intelligence"""
    
    def __init__(self, db: EnhancedBhoolamindDB, analyzer: SocialHumorAnalyzer, safety_filter: SafetyFilter):
        self.db = db
        self.analyzer = analyzer
        self.safety_filter = safety_filter
        self.logger = logging.getLogger(__name__)
    
    async def analyze_and_suggest(self, content: str, target_audience: str = "all", platform: str = "instagram") -> str:
        """Analyze content and provide humor intelligence suggestions"""
        
        # Analyze humor content
        humor_vector = self.analyzer.analyze_content_humor(content, platform)
        
        # Get target friends
        target_friends = self._get_target_friends(target_audience)
        
        # Safety evaluation
        safety_report = self.safety_filter.evaluate_content_safety(content, target_friends)
        
        # Generate response
        response = f"🎭 **HUMOR ANALYSIS**\\n\\n"
        response += f"**Type**: {humor_vector.humor_type.replace('_', ' ').title()}\\n"
        response += f"**Cultural Context**: {humor_vector.cultural_context}\\n"
        response += f"**Appropriateness**: {humor_vector.relationship_appropriateness:.1%}\\n"
        response += f"**Social Impact**: {humor_vector.social_impact_score:.1%}\\n\\n"
        
        if safety_report["overall_safe"]:
            response += "✅ **SAFE TO POST**\\n"
            response += f"Safe for {len(safety_report['safe_for'])} friends\\n\\n"
        else:
            response += "⚠️ **REVIEW NEEDED**\\n"
            response += f"Risky for {len(safety_report['risky_for'])} friends\\n"
            for warning in safety_report["warnings"][:2]:
                response += f"• {warning}\\n"
            response += "\\n"
        
        if safety_report["suggestions"]:
            response += "💡 **Suggestions**:\\n"
            for suggestion in safety_report["suggestions"][:3]:
                response += f"• {suggestion}\\n"
        
        # Store analysis
        self.db.add_humor_vector(humor_vector)
        
        return response
    
    async def get_daily_report(self) -> str:
        """Generate daily humor intelligence report"""
        insights = self.db.get_daily_humor_insights()
        
        report = f"📊 **DAILY HUMOR REPORT** - {insights['date']}\\n\\n"
        report += f"**Interactions**: {insights['total_interactions']}\\n"
        report += f"**Avg Sentiment**: {insights['avg_sentiment']:.1%}\\n"
        report += f"**Humor Effectiveness**: {insights['avg_humor_effectiveness']:.1%}\\n\\n"
        
        if insights['best_humor_types']:
            report += "🏆 **Top Humor Types**:\\n"
            for humor_type, effectiveness, count in insights['best_humor_types']:
                report += f"• {humor_type.replace('_', ' ').title()}: {effectiveness:.1%} ({count} uses)\\n"
            report += "\\n"
        
        if insights['insights']:
            report += "💡 **Key Insights**:\\n"
            for insight in insights['insights']:
                report += f"• {insight}\\n"
        
        return report
    
    def _get_target_friends(self, audience: str) -> List[str]:
        """Get list of target friends based on audience specification"""
        if audience == "all":
            # Return all friends - in real implementation, query from database
            return ["friend1", "friend2", "friend3"]
        elif audience == "close":
            return ["close_friend1", "close_friend2"]
        elif audience == "family":
            return ["family1", "family2"]
        else:
            return [audience] if audience else []

class BhoolaHumorMind:
    """Main orchestrator for the humor intelligence system"""
    
    def __init__(self, db_path: str = "memory_db.sqlite"):
        self.db = EnhancedBhoolamindDB(db_path)
        self.analyzer = SocialHumorAnalyzer(self.db)
        self.safety_filter = SafetyFilter(self.db)
        self.telegram_bot = TelegramHumorBot(self.db, self.analyzer, self.safety_filter)
        self.logger = logging.getLogger(__name__)
        
        # Setup logging
        logging.basicConfig(level=logging.INFO)
    
    def initialize_friends(self):
        """Initialize friend database with sample data"""
        sample_friends = [
            ("close_friend_1", "Rahul", "close_friend", "indian_urban", 0.8),
            ("family_mom", "Mom", "family", "traditional", 0.3),
            ("colleague_1", "Priya", "colleague", "professional", 0.5),
            ("acquaintance_1", "Random Guy", "acquaintance", "universal", 0.6)
        ]
        
        for friend_data in sample_friends:
            self.db.add_friend(*friend_data)
        
        self.logger.info("Initialized friend database")
    
    async def process_content(self, content: str, platform: str = "instagram", 
                             target_audience: str = "all") -> str:
        """Process content through humor intelligence pipeline"""
        return await self.telegram_bot.analyze_and_suggest(content, target_audience, platform)
    
    async def get_daily_insights(self) -> str:
        """Get daily humor insights and recommendations"""
        return await self.telegram_bot.get_daily_report()
    
    def log_interaction_feedback(self, content_id: str, friend_id: str, 
                                reaction_type: str, sentiment: float):
        """Log interaction feedback for learning"""
        interaction = SocialInteraction(
            interaction_id=f"{content_id}_{friend_id}_{datetime.now().timestamp()}",
            friend_id=friend_id,
            content_id=content_id,
            interaction_type=reaction_type,
            response_sentiment=sentiment,
            cultural_context="indian_urban",
            timestamp=datetime.now()
        )
        
        self.db.log_social_interaction(interaction)
        self.logger.info(f"Logged feedback: {reaction_type} from {friend_id}")

# CLI Interface for easy testing
async def main():
    """Main CLI interface for testing"""
    humor_mind = BhoolaHumorMind()
    
    print("🎭 BhoolaHumorMind v1.5 - Social Network Humor Intelligence")
    print("=" * 60)
    
    # Initialize if needed
    humor_mind.initialize_friends()
    
    while True:
        print("\\nOptions:")
        print("1. Analyze content")
        print("2. Daily report")
        print("3. Log feedback")
        print("4. Exit")
        
        choice = input("\\nChoose option: ").strip()
        
        if choice == "1":
            content = input("Enter content to analyze: ")
            audience = input("Target audience (all/close/family/specific): ") or "all"
            result = await humor_mind.process_content(content, "instagram", audience)
            print(f"\\n{result}")
        
        elif choice == "2":
            report = await humor_mind.get_daily_insights()
            print(f"\\n{report}")
        
        elif choice == "3":
            content_id = input("Content ID: ")
            friend_id = input("Friend ID: ")
            reaction = input("Reaction (like/comment/share): ")
            sentiment = float(input("Sentiment (-1 to 1): ") or "0.5")
            humor_mind.log_interaction_feedback(content_id, friend_id, reaction, sentiment)
            print("✅ Feedback logged")
        
        elif choice == "4":
            break
        
        else:
            print("Invalid option")

if __name__ == "__main__":
    asyncio.run(main())
