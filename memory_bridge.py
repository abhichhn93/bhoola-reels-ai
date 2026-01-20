"""
Enhanced Memory Integration Bridge
Connects the new humor intelligence with the existing memory system
"""

import sqlite3
import json
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any
from pathlib import Path

# Import existing memory components
try:
    from memory_middleware import MemoryAPI
    from create_memory_db import create_memory_database
    MEMORY_SYSTEM_AVAILABLE = True
except ImportError:
    MEMORY_SYSTEM_AVAILABLE = False

from enhanced_humor_mind import EnhancedBhoolamindDB, HumorVector, SocialInteraction

class MemoryBridge:
    """Bridge between enhanced humor system and existing memory system"""
    
    def __init__(self, 
                 enhanced_db_path: str = "memory_db.sqlite",
                 legacy_db_path: str = "memory_db.sqlite"):
        self.enhanced_db = EnhancedBhoolamindDB(enhanced_db_path)
        self.legacy_db_path = legacy_db_path
        self.logger = logging.getLogger(__name__)
        
        self._ensure_bridge_tables()
    
    def _ensure_bridge_tables(self):
        """Ensure bridge tables exist in the legacy database"""
        conn = sqlite3.connect(self.legacy_db_path)
        cursor = conn.cursor()
        
        # Create bridge table for humor learning
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS humor_learnings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content_id TEXT UNIQUE NOT NULL,
            humor_type TEXT NOT NULL,
            effectiveness_score REAL,
            cultural_context TEXT,
            friend_reactions TEXT,  -- JSON
            learned_insights TEXT,  -- JSON
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)
        
        # Create bridge table for social interactions
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS social_learning_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_type TEXT NOT NULL,  -- humor_success, humor_failure, social_insight
            event_data TEXT NOT NULL,  -- JSON
            learning_value REAL,  -- 0-1 how valuable this learning is
            context_tags TEXT,  -- JSON array
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)
        
        # Claude conversation tracking table (as recommended by Claude)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS claude_conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_date DATE NOT NULL,
            session_duration INTEGER,
            humor_attempts INTEGER,
            average_humor_rating REAL,
            key_learnings TEXT,
            technical_decisions TEXT,
            bit_worthy_content TEXT,
            user_feedback_pattern TEXT,
            next_session_context TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)
        
        # Cross-AI memory sharing table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS ai_conversation_insights (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ai_platform TEXT NOT NULL,  -- 'claude', 'chatgpt', 'copilot'
            conversation_date DATE NOT NULL,
            key_topics TEXT,  -- JSON array
            humor_feedback TEXT,  -- JSON object
            project_decisions TEXT,  -- JSON array
            communication_insights TEXT,  -- JSON object
            engagement_level INTEGER DEFAULT 7,
            memory_export TEXT,  -- Full context for sharing
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)
        
        conn.commit()
        conn.close()
        self.logger.info("Bridge tables initialized")
    
    def sync_humor_learning(self, content_id: str, humor_vector: HumorVector, 
                           interactions: List[SocialInteraction]):
        """Sync humor learning to the legacy memory system"""
        
        # Calculate effectiveness from interactions
        if interactions:
            avg_sentiment = sum(i.response_sentiment for i in interactions) / len(interactions)
            effectiveness = max(0, avg_sentiment)  # Convert to 0-1 scale
        else:
            effectiveness = 0.5  # Default if no interactions
        
        # Prepare friend reactions data
        friend_reactions = {}
        for interaction in interactions:
            friend_reactions[interaction.friend_id] = {
                'reaction_type': interaction.interaction_type,
                'sentiment': interaction.response_sentiment,
                'timestamp': interaction.timestamp.isoformat()
            }
        
        # Generate insights
        insights = self._generate_humor_insights(humor_vector, interactions)
        
        # Store in legacy database
        conn = sqlite3.connect(self.legacy_db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
        INSERT OR REPLACE INTO humor_learnings 
        (content_id, humor_type, effectiveness_score, cultural_context, 
         friend_reactions, learned_insights)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            content_id,
            humor_vector.humor_type,
            effectiveness,
            humor_vector.cultural_context,
            json.dumps(friend_reactions),
            json.dumps(insights)
        ))
        
        conn.commit()
        conn.close()
        
        self.logger.info(f"Synced humor learning for content: {content_id}")
    
    def log_social_learning_event(self, event_type: str, event_data: Dict, 
                                  learning_value: float, context_tags: List[str]):
        """Log a social learning event"""
        conn = sqlite3.connect(self.legacy_db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
        INSERT INTO social_learning_events 
        (event_type, event_data, learning_value, context_tags)
        VALUES (?, ?, ?, ?)
        """, (
            event_type,
            json.dumps(event_data),
            learning_value,
            json.dumps(context_tags)
        ))
        
        conn.commit()
        conn.close()
        
        self.logger.info(f"Logged social learning event: {event_type}")
    
    def get_historical_humor_patterns(self, limit: int = 50) -> List[Dict]:
        """Get historical humor patterns for learning"""
        conn = sqlite3.connect(self.legacy_db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
        SELECT humor_type, AVG(effectiveness_score), COUNT(*), 
               cultural_context, learned_insights
        FROM humor_learnings 
        GROUP BY humor_type, cultural_context
        ORDER BY AVG(effectiveness_score) DESC
        LIMIT ?
        """, (limit,))
        
        results = cursor.fetchall()
        conn.close()
        
        patterns = []
        for row in results:
            patterns.append({
                'humor_type': row[0],
                'avg_effectiveness': row[1],
                'usage_count': row[2],
                'cultural_context': row[3],
                'insights': json.loads(row[4]) if row[4] else []
            })
        
        return patterns
    
    def get_friend_learning_history(self, friend_id: str) -> Dict:
        """Get learning history for a specific friend"""
        conn = sqlite3.connect(self.legacy_db_path)
        cursor = conn.cursor()
        
        # Get humor interactions
        cursor.execute("""
        SELECT hl.humor_type, hl.effectiveness_score, hl.friend_reactions, hl.created_at
        FROM humor_learnings hl
        WHERE JSON_EXTRACT(hl.friend_reactions, '$.' || ?) IS NOT NULL
        ORDER BY hl.created_at DESC
        LIMIT 20
        """, (friend_id,))
        
        interactions = cursor.fetchall()
        conn.close()
        
        # Process the data
        history = {
            'friend_id': friend_id,
            'total_interactions': len(interactions),
            'humor_preferences': {},
            'avg_sentiment': 0,
            'recent_interactions': []
        }
        
        if interactions:
            total_sentiment = 0
            humor_counts = {}
            
            for interaction in interactions:
                humor_type = interaction[0]
                effectiveness = interaction[1]
                reactions_data = json.loads(interaction[2])
                timestamp = interaction[3]
                
                # Count humor types
                humor_counts[humor_type] = humor_counts.get(humor_type, 0) + 1
                
                # Sum sentiment
                if friend_id in reactions_data:
                    total_sentiment += reactions_data[friend_id]['sentiment']
                
                history['recent_interactions'].append({
                    'humor_type': humor_type,
                    'effectiveness': effectiveness,
                    'timestamp': timestamp
                })
            
            history['avg_sentiment'] = total_sentiment / len(interactions)
            history['humor_preferences'] = humor_counts
        
        return history
    
    def generate_ai_context_export(self) -> str:
        """Generate AI context for export to external AIs (Claude, ChatGPT)"""
        
        # Get humor patterns
        patterns = self.get_historical_humor_patterns(30)
        
        # Get recent social learning events
        conn = sqlite3.connect(self.legacy_db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
        SELECT event_type, event_data, learning_value, context_tags, created_at
        FROM social_learning_events
        ORDER BY created_at DESC
        LIMIT 20
        """)
        
        recent_events = cursor.fetchall()
        conn.close()
        
        # Build context document
        context = f"""# BhoolaReelsAI - Social Network Humor Intelligence Context
Generated: {datetime.now().isoformat()}

## Humor Intelligence Summary

### Top Performing Humor Types
"""
        
        for pattern in patterns[:5]:
            context += f"- **{pattern['humor_type'].replace('_', ' ').title()}**: "
            context += f"{pattern['avg_effectiveness']:.1%} effectiveness "
            context += f"({pattern['usage_count']} uses)\\n"
        
        context += f"\\n### Recent Learning Events\\n"
        
        for event in recent_events[:10]:
            event_data = json.loads(event[1])
            context += f"- **{event[0]}**: "
            context += f"Learning value {event[2]:.1%} "
            context += f"({event[4]})\\n"
        
        context += f"\\n### Cultural Context Insights\\n"
        
        cultural_insights = {}
        for pattern in patterns:
            cultural_context = pattern['cultural_context']
            if cultural_context not in cultural_insights:
                cultural_insights[cultural_context] = []
            cultural_insights[cultural_context].append(pattern)
        
        for context_type, context_patterns in cultural_insights.items():
            avg_effectiveness = sum(p['avg_effectiveness'] for p in context_patterns) / len(context_patterns)
            context += f"- **{context_type}**: {avg_effectiveness:.1%} avg effectiveness\\n"
        
        context += f"\\n### System Status\\n"
        context += f"- Enhanced database: Active\\n"
        context += f"- Memory bridge: Connected\\n"
        context += f"- Social tracking: Enabled\\n"
        context += f"- Learning mode: Continuous\\n"
        
        context += f"\\n### Next Session Recommendations\\n"
        context += f"1. Focus on {patterns[0]['humor_type']} humor (best performing)\\n"
        context += f"2. Expand cultural context analysis\\n"
        context += f"3. Improve friend categorization accuracy\\n"
        context += f"4. Test safety filters with edge cases\\n"
        
        return context
    
    def _generate_humor_insights(self, humor_vector: HumorVector, 
                                interactions: List[SocialInteraction]) -> List[str]:
        """Generate insights from humor data"""
        insights = []
        
        # Effectiveness insights
        if interactions:
            avg_sentiment = sum(i.response_sentiment for i in interactions) / len(interactions)
            if avg_sentiment > 0.7:
                insights.append("High effectiveness - replicate this approach")
            elif avg_sentiment < 0.3:
                insights.append("Low effectiveness - avoid this style")
            else:
                insights.append("Moderate effectiveness - room for improvement")
        
        # Cultural context insights
        if humor_vector.cultural_context == "indian_urban":
            insights.append("Urban Indian context resonates well")
        
        # Humor type insights
        if humor_vector.humor_type == "self_deprecating":
            insights.append("Self-deprecating humor shows good relatability")
        elif humor_vector.humor_type == "observational":
            insights.append("Observational humor demonstrates social awareness")
        
        # Safety insights
        if humor_vector.relationship_appropriateness > 0.8:
            insights.append("Safe for most relationships")
        elif humor_vector.relationship_appropriateness < 0.5:
            insights.append("Consider audience before sharing")
        
        return insights

class CrossAIContextManager:
    """Manages context for cross-AI compatibility (Claude, ChatGPT, Copilot)"""
    
    def __init__(self, memory_bridge: MemoryBridge):
        self.bridge = memory_bridge
        self.logger = logging.getLogger(__name__)
        self.context_dir = Path("ai_context_exports")
        self.context_dir.mkdir(exist_ok=True)
    
    def export_for_claude(self) -> str:
        """Export context specifically formatted for Claude"""
        context = self.bridge.generate_ai_context_export()
        
        claude_context = f"""# Claude AI Context - BhoolaReelsAI
{context}

## Claude-Specific Instructions
- Use this humor intelligence data to provide better content analysis
- Reference friend categories when giving social advice
- Consider cultural context in recommendations
- Apply safety filters based on relationship appropriateness scores

## Integration Points
- Humor type detection can inform content strategy
- Social interaction patterns help predict engagement
- Cultural context markers guide appropriate responses
"""
        
        # Save to file
        filename = f"claude_context_{datetime.now().strftime('%Y%m%d_%H%M')}.md"
        filepath = self.context_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(claude_context)
        
        self.logger.info(f"Claude context exported to: {filepath}")
        return claude_context
    
    def export_for_chatgpt(self) -> str:
        """Export context specifically formatted for ChatGPT"""
        context = self.bridge.generate_ai_context_export()
        
        chatgpt_context = f"""# ChatGPT Context - BhoolaReelsAI Social Humor Intelligence

{context}

## ChatGPT Integration Guidelines
1. **Humor Analysis**: Use effectiveness scores to guide content suggestions
2. **Social Awareness**: Apply friend categorization in relationship advice
3. **Cultural Sensitivity**: Reference cultural context for appropriate responses
4. **Learning Loop**: Incorporate user feedback to improve recommendations

## Usage Patterns
- High-performing humor types should be prioritized in suggestions
- Cultural context should influence language and reference choices
- Safety scores should gate content recommendations
- Friend interaction history informs personalization

## Conversation Starters
Based on this data, you can:
- Suggest humor styles that work best for the user
- Provide culturally appropriate content ideas
- Warn about potentially risky content
- Recommend friend-specific approaches
"""
        
        # Save to file
        filename = f"chatgpt_context_{datetime.now().strftime('%Y%m%d_%H%M')}.json"
        filepath = self.context_dir / filename
        
        # Also create JSON format for API integration
        json_context = {
            "system_role": "BhoolaReelsAI Social Humor Intelligence Assistant",
            "context_data": context,
            "integration_guidelines": [
                "Use effectiveness scores for content suggestions",
                "Apply cultural context for appropriate responses",
                "Consider friend categories in social advice",
                "Reference safety scores for content filtering"
            ],
            "last_updated": datetime.now().isoformat()
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(json_context, f, indent=2)
        
        self.logger.info(f"ChatGPT context exported to: {filepath}")
        return chatgpt_context
    
    def export_for_copilot(self) -> str:
        """Export context specifically formatted for GitHub Copilot"""
        context = self.bridge.generate_ai_context_export()
        
        copilot_context = f"""/*
GitHub Copilot Context - BhoolaReelsAI
{context}

Copilot Integration Notes:
- This system tracks humor effectiveness and social interactions
- Use humor_type classifications in code suggestions
- Consider cultural_context when generating content
- Apply safety_scores for appropriate filtering
- Friend categories: close_friend, family, colleague, acquaintance
*/

// BhoolaReelsAI Humor Intelligence Data Structure
interface HumorVector {{
    content_id: string;
    humor_type: 'self_deprecating' | 'observational' | 'wordplay' | 'cultural_reference';
    cultural_context: 'indian_urban' | 'professional' | 'universal';
    relationship_appropriateness: number; // 0-1 scale
    social_impact_score: number; // 0-1 scale
}}

// Use this context when:
// 1. Generating humor analysis code
// 2. Creating social interaction handlers
// 3. Building safety filters
// 4. Implementing cultural context detection
"""
        
        # Save to file
        filename = f"copilot_context_{datetime.now().strftime('%Y%m%d_%H%M')}.js"
        filepath = self.context_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(copilot_context)
        
        self.logger.info(f"Copilot context exported to: {filepath}")
        return copilot_context
    
    def export_unified_context(self) -> Dict[str, str]:
        """Export unified context for all AIs"""
        return {
            'claude': self.export_for_claude(),
            'chatgpt': self.export_for_chatgpt(),
            'copilot': self.export_for_copilot(),
            'timestamp': datetime.now().isoformat()
        }

# Main integration function
def setup_enhanced_integration():
    """Setup the enhanced integration system"""
    logger = logging.getLogger(__name__)
    
    # Initialize bridge
    bridge = MemoryBridge()
    
    # Initialize context manager
    context_manager = CrossAIContextManager(bridge)
    
    logger.info("Enhanced integration setup completed")
    
    return bridge, context_manager

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    print("🔗 Setting up Enhanced Memory Integration...")
    bridge, context_manager = setup_enhanced_integration()
    
    print("📤 Exporting AI contexts...")
    contexts = context_manager.export_unified_context()
    
    print("✅ Integration setup completed!")
    print(f"Context files saved to: {context_manager.context_dir}")
    
    for ai_name, context in contexts.items():
        if ai_name != 'timestamp':
            print(f"- {ai_name}: {len(context)} characters")
