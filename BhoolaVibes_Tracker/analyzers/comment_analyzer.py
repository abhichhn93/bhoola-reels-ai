#!/usr/bin/env python3
"""
Advanced Comment Analyzer and Viral Pattern Learning System

This module analyzes Instagram reel comments, categorizes content, learns viral patterns,
and generates AI-powered humor lines based on Indian cultural context and user preferences.

Author: AI Assistant for Abhichauhan
Date: July 16, 2025
"""

import json
import re
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, asdict
from enum import Enum
try:
    import nltk
    NLTK_AVAILABLE = True
except ImportError:
    NLTK_AVAILABLE = False

try:
    from textblob import TextBlob
    TEXTBLOB_AVAILABLE = True
except ImportError:
    TEXTBLOB_AVAILABLE = False

try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ContentCategory(Enum):
    """Content categorization system"""
    VERY_GOOD = "very_good"
    GOOD = "good"
    OK_OK = "ok_ok"
    BAD = "bad"
    VERY_BAD = "very_bad"
    VIRAL = "viral"
    ROMANTIC = "romantic"
    FRIENDSHIP = "friendship"
    SEXUAL = "sexual"
    ANIMATION = "animation"
    DEEP = "deep"
    POETIC = "poetic"
    STUPID = "stupid"
    RELATABLE = "relatable"
    INDIAN_HUMOR = "indian_humor"

class ShareContext(Enum):
    """Social sharing context categorization"""
    VERY_CLOSE_FRIENDS = "very_close_friends"
    DRINKING_BUDDIES = "drinking_buddies"
    COLLEGE_FRIENDS = "college_friends"
    TRIP_FRIENDS = "trip_friends"
    OFFICIAL_FRIENDS = "official_friends"
    GIRLFRIEND = "girlfriend"
    FAMILY = "family"
    STRANGERS = "strangers"
    PUBLIC_STORY = "public_story"

@dataclass
class CommentAnalysis:
    """Structure for comment analysis data"""
    comment_text: str
    likes: int
    replies: int
    sentiment: float
    humor_score: float
    relatability_score: float
    viral_potential: float
    indian_context_score: float
    category_scores: Dict[str, float]
    extracted_patterns: List[str]
    timestamp: str

@dataclass
class ReelData:
    """Structure for reel data and analysis"""
    reel_id: str
    caption: str
    music_id: str
    music_name: str
    video_length: float
    likes: int
    comments_count: int
    shares: int
    saves: int
    user_category: ContentCategory
    user_rating: float
    share_contexts: List[ShareContext]
    top_comments: List[CommentAnalysis]
    viral_elements: Dict[str, Any]
    learning_insights: Dict[str, Any]
    timestamp: str

class CommentAnalyzer:
    def __init__(self, data_dir: str = "./data"):
        """
        Initialize the Comment Analyzer
        
        Args:
            data_dir: Directory to store analysis data
        """
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
        
        # Create subdirectories
        self.comments_dir = self.data_dir / "comments"
        self.patterns_dir = self.data_dir / "patterns"
        self.insights_dir = self.data_dir / "insights"
        self.generated_content_dir = self.data_dir / "generated_content"
        
        for dir_path in [self.comments_dir, self.patterns_dir, self.insights_dir, self.generated_content_dir]:
            dir_path.mkdir(exist_ok=True)
        
        # Load or initialize pattern databases
        self.viral_patterns = self._load_viral_patterns()
        self.humor_patterns = self._load_humor_patterns()
        self.indian_context_patterns = self._load_indian_patterns()
        self.user_preferences = self._load_user_preferences()
        
        logger.info("Comment Analyzer initialized successfully")

    def _load_viral_patterns(self) -> Dict[str, Any]:
        """Load viral pattern database"""
        pattern_file = self.patterns_dir / "viral_patterns.json"
        if pattern_file.exists():
            with open(pattern_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        # Initialize with basic patterns
        return {
            "music_video_combinations": {},
            "successful_formats": [],
            "timing_patterns": {},
            "engagement_triggers": [],
            "indian_viral_elements": [
                "relatable college moments",
                "desi family dynamics",
                "bollywood references",
                "regional language mixing",
                "festival celebrations",
                "street food reactions",
                "arranged marriage jokes",
                "cricket references"
            ]
        }

    def _load_humor_patterns(self) -> Dict[str, Any]:
        """Load humor pattern database"""
        humor_file = self.patterns_dir / "humor_patterns.json"
        if humor_file.exists():
            with open(humor_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        return {
            "successful_punchlines": [],
            "timing_structures": [],
            "cultural_references": [],
            "emotional_triggers": [],
            "language_patterns": {
                "hinglish": [],
                "regional_slang": [],
                "generational_language": []
            }
        }

    def _load_indian_patterns(self) -> Dict[str, Any]:
        """Load Indian cultural context patterns"""
        indian_file = self.patterns_dir / "indian_context.json"
        if indian_file.exists():
            with open(indian_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        return {
            "cultural_references": [
                "sharma ji ka beta", "arranged marriage", "engineering/doctor pressure",
                "cricket obsession", "bollywood dialogues", "festival chaos",
                "traffic problems", "jugaad solutions", "family whatsapp groups"
            ],
            "regional_contexts": {
                "north_india": ["punjabi references", "delhi metro", "chandni chowk"],
                "south_india": ["filter coffee", "technical education", "traditional values"],
                "west_india": ["bollywood", "business mindset", "street food"],
                "east_india": ["intellectual discussions", "fish curry", "cultural festivals"]
            },
            "generational_gaps": [
                "parents vs social media", "traditional vs modern values",
                "arranged vs love marriage", "joint family dynamics"
            ]
        }

    def _load_user_preferences(self) -> Dict[str, Any]:
        """Load user preference data"""
        pref_file = self.data_dir / "user_preferences.json"
        if pref_file.exists():
            with open(pref_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        return {
            "favorite_categories": {},
            "sharing_patterns": {},
            "humor_style": "observational",
            "cultural_alignment": "urban_indian",
            "friend_group_dynamics": {}
        }

    def analyze_comment(self, comment_text: str, likes: int = 0, replies: int = 0) -> CommentAnalysis:
        """
        Analyze a single comment for various metrics
        
        Args:
            comment_text: The comment text to analyze
            likes: Number of likes on the comment
            replies: Number of replies to the comment
            
        Returns:
            CommentAnalysis object with detailed analysis
        """
        # Sentiment analysis
        if TEXTBLOB_AVAILABLE:
            blob = TextBlob(comment_text)
            sentiment = blob.sentiment.polarity
        else:
            # Basic sentiment analysis fallback
            positive_words = ['good', 'great', 'awesome', 'love', 'amazing', 'best', 'perfect']
            negative_words = ['bad', 'terrible', 'awful', 'hate', 'worst', 'horrible']
            words = comment_text.lower().split()
            pos_count = sum(1 for word in words if word in positive_words)
            neg_count = sum(1 for word in words if word in negative_words)
            sentiment = (pos_count - neg_count) / max(len(words), 1)
        
        # Calculate various scores
        humor_score = self._calculate_humor_score(comment_text)
        relatability_score = self._calculate_relatability_score(comment_text)
        viral_potential = self._calculate_viral_potential(comment_text, likes, replies)
        indian_context_score = self._calculate_indian_context_score(comment_text)
        
        # Category scoring
        category_scores = self._score_categories(comment_text)
        
        # Extract patterns
        extracted_patterns = self._extract_patterns(comment_text)
        
        return CommentAnalysis(
            comment_text=comment_text,
            likes=likes,
            replies=replies,
            sentiment=sentiment,
            humor_score=humor_score,
            relatability_score=relatability_score,
            viral_potential=viral_potential,
            indian_context_score=indian_context_score,
            category_scores=category_scores,
            extracted_patterns=extracted_patterns,
            timestamp=datetime.now().isoformat()
        )

    def _calculate_humor_score(self, text: str) -> float:
        """Calculate humor score based on patterns and context"""
        score = 0.0
        text_lower = text.lower()
        
        # Check for humor indicators
        humor_indicators = [
            "lol", "haha", "😂", "🤣", "funny", "hilarious",
            "comedy", "joke", "meme", "savage", "roast"
        ]
        
        for indicator in humor_indicators:
            if indicator in text_lower:
                score += 0.1
        
        # Check for Indian humor patterns
        indian_humor = [
            "bhai", "yaar", "dude", "matlab", "kya baat hai",
            "sharma ji", "engineering", "arranged marriage"
        ]
        
        for pattern in indian_humor:
            if pattern in text_lower:
                score += 0.15
        
        return min(score, 1.0)

    def _calculate_relatability_score(self, text: str) -> float:
        """Calculate how relatable the content is"""
        score = 0.0
        text_lower = text.lower()
        
        relatable_terms = [
            "same", "relatable", "me too", "exactly", "this is me",
            "story of my life", "so true", "accurate", "facts"
        ]
        
        for term in relatable_terms:
            if term in text_lower:
                score += 0.2
        
        return min(score, 1.0)

    def _calculate_viral_potential(self, text: str, likes: int, replies: int) -> float:
        """Calculate viral potential based on engagement and content"""
        # Base score from engagement
        engagement_score = min((likes * 0.1 + replies * 0.2) / 100, 0.5)
        
        # Content viral indicators
        viral_indicators = [
            "viral", "trending", "everyone should see this",
            "share this", "tag your friends", "this needs more views"
        ]
        
        content_score = 0.0
        text_lower = text.lower()
        for indicator in viral_indicators:
            if indicator in text_lower:
                content_score += 0.1
        
        return min(engagement_score + content_score, 1.0)

    def _calculate_indian_context_score(self, text: str) -> float:
        """Calculate how much the content relates to Indian context"""
        score = 0.0
        text_lower = text.lower()
        
        for reference in self.indian_context_patterns["cultural_references"]:
            if reference.lower() in text_lower:
                score += 0.1
        
        # Check for Hindi/regional language words
        indian_words = [
            "bhai", "yaar", "didi", "uncle", "aunty", "ji", "hai",
            "kya", "matlab", "achha", "theek", "bas", "chal"
        ]
        
        for word in indian_words:
            if word in text_lower:
                score += 0.05
        
        return min(score, 1.0)

    def _score_categories(self, text: str) -> Dict[str, float]:
        """Score text against different content categories"""
        scores = {}
        text_lower = text.lower()
        
        # Define category keywords
        category_keywords = {
            ContentCategory.ROMANTIC.value: ["love", "heart", "romantic", "couple", "relationship", "valentine"],
            ContentCategory.FRIENDSHIP.value: ["friend", "bestie", "squad", "gang", "together", "bond"],
            ContentCategory.SEXUAL.value: ["hot", "sexy", "attractive", "bold", "intimate"],
            ContentCategory.DEEP.value: ["deep", "philosophical", "meaning", "life", "truth", "reality"],
            ContentCategory.POETIC.value: ["poetry", "shayari", "words", "beautiful", "poetic", "verses"],
            ContentCategory.STUPID.value: ["stupid", "dumb", "nonsense", "silly", "ridiculous", "waste"],
            ContentCategory.RELATABLE.value: ["relatable", "same", "me too", "exactly", "story of my life"]
        }
        
        for category, keywords in category_keywords.items():
            score = 0.0
            for keyword in keywords:
                if keyword in text_lower:
                    score += 0.2
            scores[category] = min(score, 1.0)
        
        return scores

    def _extract_patterns(self, text: str) -> List[str]:
        """Extract linguistic and structural patterns from text"""
        patterns = []
        
        # Extract hashtags
        hashtags = re.findall(r'#\w+', text)
        if hashtags:
            patterns.extend([f"hashtag:{tag}" for tag in hashtags])
        
        # Extract mentions
        mentions = re.findall(r'@\w+', text)
        if mentions:
            patterns.extend([f"mention:{mention}" for mention in mentions])
        
        # Extract emojis (basic pattern)
        emoji_pattern = re.compile(r'[\U0001F600-\U0001F64F\U0001F300-\U0001F5FF\U0001F680-\U0001F6FF\U0001F1E0-\U0001F1FF]')
        emojis = emoji_pattern.findall(text)
        if emojis:
            patterns.append(f"emoji_count:{len(emojis)}")
        
        # Structural patterns
        if len(text.split()) <= 5:
            patterns.append("short_format")
        elif len(text.split()) > 20:
            patterns.append("long_format")
        
        if text.count('!') > 1:
            patterns.append("high_excitement")
        
        if text.count('?') > 0:
            patterns.append("questioning")
        
        return patterns

    def analyze_reel_complete(self, reel_data: Dict[str, Any]) -> ReelData:
        """
        Complete analysis of a reel including comments, music, and viral elements
        
        Args:
            reel_data: Dictionary containing all reel information
            
        Returns:
            ReelData object with complete analysis
        """
        # Analyze top comments
        top_comments = []
        if 'comments' in reel_data:
            for comment_data in reel_data['comments'][:5]:  # Top 5 comments
                comment_analysis = self.analyze_comment(
                    comment_data['text'],
                    comment_data.get('likes', 0),
                    comment_data.get('replies', 0)
                )
                top_comments.append(comment_analysis)
        
        # Analyze viral elements
        viral_elements = self._analyze_viral_elements(reel_data, top_comments)
        
        # Generate learning insights
        learning_insights = self._generate_learning_insights(reel_data, top_comments, viral_elements)
        
        return ReelData(
            reel_id=reel_data.get('id', ''),
            caption=reel_data.get('caption', ''),
            music_id=reel_data.get('music_id', ''),
            music_name=reel_data.get('music_name', ''),
            video_length=reel_data.get('video_length', 0.0),
            likes=reel_data.get('likes', 0),
            comments_count=reel_data.get('comments_count', 0),
            shares=reel_data.get('shares', 0),
            saves=reel_data.get('saves', 0),
            user_category=ContentCategory(reel_data.get('user_category', 'ok_ok')),
            user_rating=reel_data.get('user_rating', 3.0),
            share_contexts=[ShareContext(ctx) for ctx in reel_data.get('share_contexts', [])],
            top_comments=top_comments,
            viral_elements=viral_elements,
            learning_insights=learning_insights,
            timestamp=datetime.now().isoformat()
        )

    def _analyze_viral_elements(self, reel_data: Dict[str, Any], comments: List[CommentAnalysis]) -> Dict[str, Any]:
        """Analyze what makes content viral"""
        viral_elements = {
            "music_pattern": {
                "music_id": reel_data.get('music_id'),
                "music_popularity": self._calculate_music_popularity(reel_data.get('music_id')),
                "music_emotion": self._analyze_music_emotion(reel_data.get('music_name', ''))
            },
            "comment_patterns": {
                "average_humor_score": sum(c.humor_score for c in comments) / len(comments) if comments else 0,
                "average_relatability": sum(c.relatability_score for c in comments) / len(comments) if comments else 0,
                "dominant_sentiments": self._get_dominant_sentiments(comments),
                "viral_comment_triggers": self._identify_viral_triggers(comments)
            },
            "content_structure": {
                "caption_length": len(reel_data.get('caption', '')),
                "hashtag_count": reel_data.get('caption', '').count('#'),
                "mention_count": reel_data.get('caption', '').count('@'),
                "video_length": reel_data.get('video_length', 0)
            },
            "engagement_metrics": {
                "like_to_view_ratio": reel_data.get('likes', 0) / max(reel_data.get('views', 1), 1),
                "comment_to_like_ratio": reel_data.get('comments_count', 0) / max(reel_data.get('likes', 1), 1),
                "save_rate": reel_data.get('saves', 0) / max(reel_data.get('views', 1), 1)
            }
        }
        
        return viral_elements

    def _generate_learning_insights(self, reel_data: Dict[str, Any], comments: List[CommentAnalysis], viral_elements: Dict[str, Any]) -> Dict[str, Any]:
        """Generate insights for AI learning"""
        insights = {
            "why_user_liked": self._analyze_user_preference(reel_data),
            "viral_success_factors": self._identify_success_factors(viral_elements),
            "humor_patterns": self._extract_humor_patterns(comments),
            "cultural_resonance": self._analyze_cultural_fit(comments),
            "sharing_psychology": self._analyze_sharing_behavior(reel_data.get('share_contexts', [])),
            "improvement_suggestions": self._generate_improvement_suggestions(reel_data, viral_elements),
            "ai_generation_hints": self._create_generation_hints(comments, viral_elements)
        }
        
        return insights

    def generate_humor_lines(self, category: ContentCategory, context: ShareContext, count: int = 5) -> List[Dict[str, Any]]:
        """
        Generate AI-powered humor lines based on learned patterns
        
        Args:
            category: Content category to generate for
            context: Sharing context (friend group type)
            count: Number of lines to generate
            
        Returns:
            List of generated humor lines with metadata
        """
        generated_lines = []
        
        # Base templates based on category and context
        templates = self._get_humor_templates(category, context)
        
        for i in range(count):
            line_data = {
                "text": self._generate_single_line(templates, category, context),
                "category": category.value,
                "context": context.value,
                "predicted_viral_score": self._predict_viral_score(category, context),
                "indian_cultural_fit": self._calculate_cultural_fit(category),
                "generation_confidence": self._calculate_generation_confidence(),
                "timestamp": datetime.now().isoformat(),
                "learning_source": "pattern_analysis"
            }
            generated_lines.append(line_data)
        
        # Save generated content for learning
        self._save_generated_content(generated_lines)
        
        return generated_lines

    def _get_humor_templates(self, category: ContentCategory, context: ShareContext) -> List[str]:
        """Get humor templates based on category and context"""
        # This would be populated from learned patterns
        base_templates = {
            ContentCategory.FRIENDSHIP.value: [
                "When your friend says '{situation}' but you know '{reality}'",
                "That one friend who always '{behavior}' be like:",
                "Friend group dynamic: '{observation}'"
            ],
            ContentCategory.ROMANTIC.value: [
                "When she says '{statement}' but you're thinking '{thought}'",
                "Relationship status: '{funny_status}'",
                "Love in India be like: '{cultural_observation}'"
            ],
            ContentCategory.RELATABLE.value: [
                "POV: You're '{situation}' and '{consequence}'",
                "Me pretending to '{action}' while actually '{reality}'",
                "Indian kids when '{scenario}': '{reaction}'"
            ]
        }
        
        return base_templates.get(category.value, ["Template for {situation}"])

    def _generate_single_line(self, templates: List[str], category: ContentCategory, context: ShareContext) -> str:
        """Generate a single humor line using templates and learned patterns"""
        # This is a simplified version - in practice, this would use more sophisticated NLP
        import random
        
        template = random.choice(templates)
        
        # Fill template with context-appropriate content
        if category == ContentCategory.FRIENDSHIP:
            if context == ShareContext.COLLEGE_FRIENDS:
                return template.format(
                    situation="we'll study together",
                    reality="you'll end up discussing everything except studies",
                    behavior="shows up 2 hours late"
                )
            elif context == ShareContext.DRINKING_BUDDIES:
                return template.format(
                    situation="just one drink",
                    reality="we're calling cab at 3 AM",
                    behavior="becomes philosopher after 2 pegs"
                )
        
        # Default fallback
        return f"Generated {category.value} content for {context.value} context"

    def save_analysis_data(self, reel_analysis: ReelData) -> None:
        """Save analysis data for future learning"""
        # Save individual reel analysis
        analysis_file = self.insights_dir / f"reel_{reel_analysis.reel_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        with open(analysis_file, 'w', encoding='utf-8') as f:
            json.dump(asdict(reel_analysis), f, indent=2, ensure_ascii=False)
        
        # Update pattern databases
        self._update_pattern_databases(reel_analysis)
        
        logger.info(f"Analysis data saved for reel {reel_analysis.reel_id}")

    def _update_pattern_databases(self, reel_analysis: ReelData) -> None:
        """Update pattern databases with new learning"""
        # Update viral patterns
        if reel_analysis.user_category in [ContentCategory.VIRAL, ContentCategory.VERY_GOOD]:
            music_pattern = f"{reel_analysis.music_id}_{reel_analysis.user_category.value}"
            if music_pattern not in self.viral_patterns["music_video_combinations"]:
                self.viral_patterns["music_video_combinations"][music_pattern] = 0
            self.viral_patterns["music_video_combinations"][music_pattern] += 1
        
        # Update humor patterns from successful comments
        for comment in reel_analysis.top_comments:
            if comment.humor_score > 0.7:
                self.humor_patterns["successful_punchlines"].append({
                    "text": comment.comment_text,
                    "score": comment.humor_score,
                    "context": reel_analysis.user_category.value
                })
        
        # Save updated patterns
        self._save_pattern_databases()

    def _save_pattern_databases(self) -> None:
        """Save pattern databases to files"""
        with open(self.patterns_dir / "viral_patterns.json", 'w', encoding='utf-8') as f:
            json.dump(self.viral_patterns, f, indent=2, ensure_ascii=False)
        
        with open(self.patterns_dir / "humor_patterns.json", 'w', encoding='utf-8') as f:
            json.dump(self.humor_patterns, f, indent=2, ensure_ascii=False)

    def _save_generated_content(self, generated_lines: List[Dict[str, Any]]) -> None:
        """Save generated content for feedback learning"""
        filename = f"generated_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        filepath = self.generated_content_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(generated_lines, f, indent=2, ensure_ascii=False)

    # Placeholder methods for complex calculations
    def _calculate_music_popularity(self, music_id: str) -> float:
        """Calculate music popularity score"""
        return 0.5  # Placeholder
    
    def _analyze_music_emotion(self, music_name: str) -> str:
        """Analyze emotion of music"""
        return "upbeat"  # Placeholder
    
    def _get_dominant_sentiments(self, comments: List[CommentAnalysis]) -> List[str]:
        """Get dominant sentiments from comments"""
        return ["positive", "humorous"]  # Placeholder
    
    def _identify_viral_triggers(self, comments: List[CommentAnalysis]) -> List[str]:
        """Identify viral triggers in comments"""
        return ["relatability", "humor"]  # Placeholder
    
    def _analyze_user_preference(self, reel_data: Dict[str, Any]) -> str:
        """Analyze why user liked this content"""
        return "High relatability and humor"  # Placeholder
    
    def _identify_success_factors(self, viral_elements: Dict[str, Any]) -> List[str]:
        """Identify success factors"""
        return ["timing", "music_choice", "relatable_content"]  # Placeholder
    
    def _extract_humor_patterns(self, comments: List[CommentAnalysis]) -> Dict[str, Any]:
        """Extract humor patterns from comments"""
        return {"timing": "setup_punchline", "style": "observational"}  # Placeholder
    
    def _analyze_cultural_fit(self, comments: List[CommentAnalysis]) -> Dict[str, Any]:
        """Analyze cultural resonance"""
        return {"indian_context": 0.8, "generational_fit": 0.7}  # Placeholder
    
    def _analyze_sharing_behavior(self, share_contexts: List[str]) -> Dict[str, Any]:
        """Analyze sharing psychology"""
        return {"primary_context": "friends", "sharing_intent": "humor"}  # Placeholder
    
    def _generate_improvement_suggestions(self, reel_data: Dict[str, Any], viral_elements: Dict[str, Any]) -> List[str]:
        """Generate improvement suggestions"""
        return ["Add more cultural references", "Optimize timing"]  # Placeholder
    
    def _create_generation_hints(self, comments: List[CommentAnalysis], viral_elements: Dict[str, Any]) -> Dict[str, Any]:
        """Create hints for AI generation"""
        return {"style": "observational", "length": "short", "emotion": "humorous"}  # Placeholder
    
    def _predict_viral_score(self, category: ContentCategory, context: ShareContext) -> float:
        """Predict viral potential"""
        return 0.7  # Placeholder
    
    def _calculate_cultural_fit(self, category: ContentCategory) -> float:
        """Calculate cultural fit score"""
        return 0.8  # Placeholder
    
    def _calculate_generation_confidence(self) -> float:
        """Calculate confidence in generation"""
        return 0.6  # Placeholder

# Example usage and testing
if __name__ == "__main__":
    analyzer = CommentAnalyzer()
    
    # Test comment analysis
    sample_comment = "Bhai this is so relatable 😂 Sharma ji ka beta vibes"
    analysis = analyzer.analyze_comment(sample_comment, likes=50, replies=10)
    print(f"Comment Analysis: {analysis}")
    
    # Test humor generation
    generated_humor = analyzer.generate_humor_lines(
        ContentCategory.FRIENDSHIP,
        ShareContext.COLLEGE_FRIENDS,
        count=3
    )
    print(f"Generated Humor: {generated_humor}")
