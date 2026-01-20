"""
Basic Content Analyzer - Phase 1
Extracts basic metadata and user feedback patterns
"""

from typing import Dict, Any, Optional, List
from .base_analyzer import BaseAnalyzer
import logging

logger = logging.getLogger(__name__)

class BasicAnalyzer(BaseAnalyzer):
    """Basic analyzer for Phase 1 - metadata and user feedback"""
    
    async def analyze(self, reel_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Analyze basic reel properties and user feedback"""
        try:
            analysis = {
                "type": "basic_analysis",
                "metadata": self._extract_metadata(reel_data),
                "user_feedback": self._analyze_user_feedback(reel_data),
                "content_signals": self._extract_content_signals(reel_data)
            }
            
            return analysis
            
        except Exception as e:
            logger.error(f"Basic analysis failed: {e}")
            return None
    
    def get_requirements(self) -> List[str]:
        """No external dependencies for basic analysis"""
        return []
    
    def _extract_metadata(self, reel_data: Dict[str, Any]) -> Dict[str, Any]:
        """Extract basic metadata"""
        return {
            "duration": reel_data.get('duration'),
            "file_size": reel_data.get('file_size'),
            "dimensions": {
                "width": reel_data.get('width'),
                "height": reel_data.get('height')
            },
            "aspect_ratio": self._calculate_aspect_ratio(
                reel_data.get('width'), reel_data.get('height')
            ),
            "quality_estimate": self._estimate_quality(reel_data)
        }
    
    def _analyze_user_feedback(self, reel_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze user's rating and tags"""
        feedback = {
            "rating": reel_data.get('rating'),
            "tags": reel_data.get('tags', []),
            "has_caption": bool(reel_data.get('caption')),
            "is_forwarded": bool(reel_data.get('forwarded_from'))
        }
        
        # Categorize tags
        if feedback['tags']:
            feedback['tag_categories'] = self._categorize_tags(feedback['tags'])
        
        return feedback
    
    def _extract_content_signals(self, reel_data: Dict[str, Any]) -> Dict[str, Any]:
        """Extract content signals from available data"""
        signals = {}
        
        # Duration-based signals
        duration = reel_data.get('duration', 0)
        if duration:
            if duration < 15:
                signals['pace'] = 'fast'
            elif duration < 45:
                signals['pace'] = 'medium'
            else:
                signals['pace'] = 'slow'
        
        # File size signals (quality/length correlation)
        file_size = reel_data.get('file_size', 0)
        if file_size and duration:
            bitrate = file_size / duration if duration > 0 else 0
            if bitrate > 1000000:  # ~1MB/s
                signals['quality'] = 'high'
            elif bitrate > 500000:
                signals['quality'] = 'medium'
            else:
                signals['quality'] = 'low'
        
        return signals
    
    def _calculate_aspect_ratio(self, width: Optional[int], height: Optional[int]) -> Optional[str]:
        """Calculate and categorize aspect ratio"""
        if not width or not height:
            return None
        
        ratio = width / height
        
        if 0.55 <= ratio <= 0.58:  # ~9:16
            return "vertical"
        elif 1.7 <= ratio <= 1.8:   # ~16:9
            return "horizontal"
        elif 0.9 <= ratio <= 1.1:   # ~1:1
            return "square"
        else:
            return "custom"
    
    def _estimate_quality(self, reel_data: Dict[str, Any]) -> str:
        """Estimate video quality based on available metrics"""
        width = reel_data.get('width', 0)
        height = reel_data.get('height', 0)
        file_size = reel_data.get('file_size', 0)
        
        # Resolution-based estimation
        if width >= 1080 and height >= 1920:
            return "hd"
        elif width >= 720 and height >= 1280:
            return "sd"
        else:
            return "low"
    
    def _categorize_tags(self, tags: List[str]) -> Dict[str, List[str]]:
        """Categorize tags into different types"""
        categories = {
            "emotion": [],
            "content_type": [],
            "quality": [],
            "theme": []
        }
        
        # Define tag categories
        emotion_tags = {'funny', 'sad', 'happy', 'angry', 'excited', 'emotional', 'deep', 'motivational'}
        content_tags = {'music', 'dance', 'comedy', 'art', 'tech', 'food', 'travel', 'educational'}
        quality_tags = {'cringe', 'good', 'bad', 'amazing', 'perfect', 'trash'}
        theme_tags = {'relatable', 'viral', 'trending', 'nostalgic', 'random'}
        
        for tag in tags:
            tag_clean = tag.replace('#', '').lower()
            
            if tag_clean in emotion_tags:
                categories["emotion"].append(tag)
            elif tag_clean in content_tags:
                categories["content_type"].append(tag)
            elif tag_clean in quality_tags:
                categories["quality"].append(tag)
            elif tag_clean in theme_tags:
                categories["theme"].append(tag)
        
        return {k: v for k, v in categories.items() if v}  # Only return non-empty categories
