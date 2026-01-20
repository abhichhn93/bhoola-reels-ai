"""
Insight Engine for BhoolaVibes Tracker
Generates AI insights from user's reel consumption patterns
"""

import asyncio
import json
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from collections import Counter
import statistics

logger = logging.getLogger(__name__)

class InsightEngine:
    """Generates insights from user behavior and preferences"""
    
    def __init__(self, data_manager):
        self.data_manager = data_manager
    
    async def generate_insights(self, user_id: int) -> Optional[str]:
        """Generate comprehensive insights for a user"""
        try:
            # Get user's reels data
            reels = await self.data_manager.get_user_reels(user_id, limit=100)
            
            if len(reels) < 3:
                return None
            
            # Analyze patterns
            rating_insights = self._analyze_rating_patterns(reels)
            tag_insights = self._analyze_tag_patterns(reels)
            temporal_insights = self._analyze_temporal_patterns(reels)
            content_insights = self._analyze_content_patterns(reels)
            
            # Generate personalized insights
            insights_text = self._format_insights(
                rating_insights, tag_insights, temporal_insights, content_insights
            )
            
            # Store insights for future reference
            await self._store_insights(user_id, {
                "timestamp": datetime.now().isoformat(),
                "rating_insights": rating_insights,
                "tag_insights": tag_insights,
                "temporal_insights": temporal_insights,
                "content_insights": content_insights
            })
            
            return insights_text
            
        except Exception as e:
            logger.error(f"Error generating insights: {e}")
            return None
    
    def _analyze_rating_patterns(self, reels: List[Dict]) -> Dict[str, Any]:
        """Analyze rating patterns"""
        rated_reels = [r for r in reels if r.get('rating')]
        
        if not rated_reels:
            return {"status": "insufficient_data"}
        
        ratings = [r['rating'] for r in rated_reels]
        
        return {
            "avg_rating": statistics.mean(ratings),
            "median_rating": statistics.median(ratings),
            "rating_distribution": dict(Counter(ratings)),
            "total_rated": len(rated_reels),
            "high_rated_count": len([r for r in ratings if r >= 4]),
            "low_rated_count": len([r for r in ratings if r <= 2]),
            "rating_trend": self._calculate_rating_trend(rated_reels)
        }
    
    def _analyze_tag_patterns(self, reels: List[Dict]) -> Dict[str, Any]:
        """Analyze tag usage patterns"""
        all_tags = []
        tag_ratings = {}
        
        for reel in reels:
            if reel.get('tags') and reel.get('rating'):
                tags = reel['tags']
                rating = reel['rating']
                all_tags.extend(tags)
                
                for tag in tags:
                    if tag not in tag_ratings:
                        tag_ratings[tag] = []
                    tag_ratings[tag].append(rating)
        
        if not all_tags:
            return {"status": "no_tags"}
        
        # Calculate tag preferences
        tag_preferences = {}
        for tag, ratings in tag_ratings.items():
            tag_preferences[tag] = {
                "avg_rating": statistics.mean(ratings),
                "count": len(ratings),
                "preference_score": statistics.mean(ratings) * len(ratings)  # Weighted by frequency
            }
        
        # Sort by preference score
        sorted_tags = sorted(tag_preferences.items(), 
                           key=lambda x: x[1]['preference_score'], 
                           reverse=True)
        
        return {
            "total_tags": len(set(all_tags)),
            "most_used_tags": dict(Counter(all_tags).most_common(10)),
            "favorite_tags": sorted_tags[:5],
            "least_favorite_tags": sorted_tags[-3:] if len(sorted_tags) > 3 else [],
            "tag_preferences": tag_preferences
        }
    
    def _analyze_temporal_patterns(self, reels: List[Dict]) -> Dict[str, Any]:
        """Analyze when user watches and rates content"""
        timestamps = []
        
        for reel in reels:
            if reel.get('timestamp'):
                try:
                    ts = datetime.fromisoformat(reel['timestamp'].replace('Z', '+00:00'))
                    timestamps.append(ts.replace(tzinfo=None))
                except:
                    continue
        
        if not timestamps:
            return {"status": "no_timestamps"}
        
        # Analyze patterns
        hours = [ts.hour for ts in timestamps]
        weekdays = [ts.weekday() for ts in timestamps]  # 0=Monday, 6=Sunday
        
        # Recent activity
        recent_cutoff = datetime.now() - timedelta(days=7)
        recent_activity = len([ts for ts in timestamps if ts > recent_cutoff])
        
        return {
            "most_active_hours": dict(Counter(hours).most_common(5)),
            "most_active_weekdays": dict(Counter(weekdays).most_common()),
            "recent_activity": recent_activity,
            "total_days_active": len(set(ts.date() for ts in timestamps)),
            "activity_streak": self._calculate_activity_streak(timestamps)
        }
    
    def _analyze_content_patterns(self, reels: List[Dict]) -> Dict[str, Any]:
        """Analyze content characteristics"""
        analyzed_reels = [r for r in reels if r.get('analysis')]
        
        if not analyzed_reels:
            return {"status": "no_analysis"}
        
        durations = []
        file_sizes = []
        
        for reel in analyzed_reels:
            analysis = reel.get('analysis', {})
            metadata = analysis.get('basic_metadata', {})
            
            if metadata.get('duration'):
                durations.append(metadata['duration'])
            if metadata.get('file_size'):
                file_sizes.append(metadata['file_size'])
        
        patterns = {}
        
        if durations:
            patterns['duration'] = {
                "avg_duration": statistics.mean(durations),
                "preferred_range": "short" if statistics.mean(durations) < 30 else "medium" if statistics.mean(durations) < 60 else "long"
            }
        
        if file_sizes:
            patterns['file_size'] = {
                "avg_size_mb": statistics.mean(file_sizes) / (1024 * 1024),
                "quality_preference": "high" if statistics.mean(file_sizes) > 10 * 1024 * 1024 else "medium"
            }
        
        return patterns
    
    def _calculate_rating_trend(self, rated_reels: List[Dict]) -> str:
        """Calculate if ratings are trending up, down, or stable"""
        if len(rated_reels) < 5:
            return "insufficient_data"
        
        # Sort by timestamp
        sorted_reels = sorted(rated_reels, key=lambda x: x['timestamp'])
        
        # Compare first half vs second half
        mid_point = len(sorted_reels) // 2
        first_half_avg = statistics.mean([r['rating'] for r in sorted_reels[:mid_point]])
        second_half_avg = statistics.mean([r['rating'] for r in sorted_reels[mid_point:]])
        
        diff = second_half_avg - first_half_avg
        
        if diff > 0.3:
            return "improving"
        elif diff < -0.3:
            return "declining"
        else:
            return "stable"
    
    def _calculate_activity_streak(self, timestamps: List[datetime]) -> int:
        """Calculate current activity streak in days"""
        if not timestamps:
            return 0
        
        dates = sorted(set(ts.date() for ts in timestamps), reverse=True)
        streak = 0
        current_date = datetime.now().date()
        
        for date in dates:
            if date == current_date or date == current_date - timedelta(days=streak):
                streak += 1
                current_date = date
            else:
                break
        
        return streak
    
    def _format_insights(self, rating_insights, tag_insights, temporal_insights, content_insights) -> str:
        """Format insights into a readable message"""
        insights = ["🧠 **Your BhoolaVibes Insights**\n"]
        
        # Rating insights
        if rating_insights.get("avg_rating"):
            avg = rating_insights["avg_rating"]
            trend = rating_insights.get("rating_trend", "stable")
            
            insights.append(f"⭐ **Rating Patterns:**")
            insights.append(f"• Average rating: {avg:.1f}/5")
            
            if trend == "improving":
                insights.append("• 📈 Your ratings are improving over time!")
            elif trend == "declining":
                insights.append("• 📉 Your standards seem to be getting higher")
            else:
                insights.append("• ➡️ Your ratings are consistent")
            
            high_rated = rating_insights.get("high_rated_count", 0)
            total = rating_insights.get("total_rated", 1)
            insights.append(f"• 🔥 {high_rated}/{total} reels rated 4+ stars ({(high_rated/total)*100:.0f}%)")
            insights.append("")
        
        # Tag insights
        if tag_insights.get("favorite_tags"):
            insights.append("🏷️ **Your Content DNA:**")
            
            for tag_data in tag_insights["favorite_tags"][:3]:
                tag, data = tag_data
                avg_rating = data["avg_rating"]
                count = data["count"]
                insights.append(f"• {tag}: {avg_rating:.1f}⭐ ({count} reels)")
            
            if tag_insights.get("least_favorite_tags"):
                least_fav = tag_insights["least_favorite_tags"][0]
                insights.append(f"• Least favorite: {least_fav[0]} ({least_fav[1]['avg_rating']:.1f}⭐)")
            
            insights.append("")
        
        # Temporal insights
        if temporal_insights.get("most_active_hours"):
            insights.append("⏰ **Your Viewing Patterns:**")
            
            top_hour = max(temporal_insights["most_active_hours"].items(), key=lambda x: x[1])
            hour = top_hour[0]
            
            if 6 <= hour < 12:
                time_desc = "morning person"
            elif 12 <= hour < 17:
                time_desc = "afternoon viewer"
            elif 17 <= hour < 22:
                time_desc = "evening scroller"
            else:
                time_desc = "night owl"
            
            insights.append(f"• You're a {time_desc} (most active at {hour}:00)")
            
            streak = temporal_insights.get("activity_streak", 0)
            if streak > 1:
                insights.append(f"• 🔥 {streak}-day activity streak!")
            
            recent = temporal_insights.get("recent_activity", 0)
            insights.append(f"• {recent} reels this week")
            insights.append("")
        
        # Content insights
        if content_insights.get("duration"):
            insights.append("🎬 **Content Preferences:**")
            duration_pref = content_insights["duration"]["preferred_range"]
            avg_duration = content_insights["duration"]["avg_duration"]
            
            if duration_pref == "short":
                insights.append(f"• You prefer quick hits ({avg_duration:.0f}s average)")
            elif duration_pref == "medium":
                insights.append(f"• You like medium-length content ({avg_duration:.0f}s average)")
            else:
                insights.append(f"• You enjoy longer content ({avg_duration:.0f}s average)")
            
            insights.append("")
        
        # AI recommendations
        insights.append("🤖 **AI Recommendations:**")
        
        if tag_insights.get("favorite_tags"):
            top_tag = tag_insights["favorite_tags"][0][0]
            insights.append(f"• Look for more {top_tag} content")
        
        if rating_insights.get("avg_rating", 0) > 3.5:
            insights.append("• You have great taste! Trust your instincts")
        
        if temporal_insights.get("activity_streak", 0) > 5:
            insights.append("• Consider setting content consumption goals")
        
        insights.append("• Keep rating and tagging for better insights!")
        
        return "\n".join(insights)
    
    async def _store_insights(self, user_id: int, insights_data: Dict):
        """Store insights for future reference"""
        try:
            insights_file = f"{self.data_manager.storage_path}insights/{user_id}_{datetime.now().strftime('%Y%m%d')}.json"
            
            with open(insights_file, 'w', encoding='utf-8') as f:
                json.dump(insights_data, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Stored insights for user {user_id}")
            
        except Exception as e:
            logger.error(f"Error storing insights: {e}")
    
    async def generate_daily_summary(self, user_id: int) -> Optional[str]:
        """Generate a daily summary for the user"""
        try:
            # Get today's reels
            today = datetime.now().date()
            reels = await self.data_manager.get_user_reels(user_id, limit=50)
            today_reels = []
            
            for reel in reels:
                try:
                    reel_date = datetime.fromisoformat(reel['timestamp'].replace('Z', '+00:00')).date()
                    if reel_date == today:
                        today_reels.append(reel)
                except:
                    continue
            
            if not today_reels:
                return None
            
            # Generate summary
            rated_today = [r for r in today_reels if r.get('rating')]
            
            if not rated_today:
                return f"📱 You watched {len(today_reels)} reels today but haven't rated them yet. Rate them to get better insights!"
            
            avg_rating = statistics.mean([r['rating'] for r in rated_today])
            total_watched = len(today_reels)
            total_rated = len(rated_today)
            
            # Get tags
            all_tags = []
            for reel in rated_today:
                if reel.get('tags'):
                    all_tags.extend(reel['tags'])
            
            top_tags = Counter(all_tags).most_common(3)
            
            summary = [
                f"📊 **Daily Summary - {today.strftime('%B %d')}**\n",
                f"🎬 Watched: {total_watched} reels",
                f"⭐ Rated: {total_rated} reels (avg: {avg_rating:.1f}/5)",
            ]
            
            if top_tags:
                tag_str = ", ".join([f"{tag} ({count})" for tag, count in top_tags])
                summary.append(f"🏷️ Top themes: {tag_str}")
            
            # Mood analysis
            if avg_rating >= 4:
                summary.append("😊 You discovered some great content today!")
            elif avg_rating <= 2:
                summary.append("🤔 Tough crowd today - maybe try different creators?")
            else:
                summary.append("👍 A solid day of content discovery!")
            
            return "\n".join(summary)
            
        except Exception as e:
            logger.error(f"Error generating daily summary: {e}")
            return None
    
    async def generate_daily_top10(self, user_id: int) -> Optional[str]:
        """Generate daily top-10 insights and patterns"""
        try:
            # Get reels from the last 24 hours
            yesterday = datetime.now() - timedelta(days=1)
            recent_reels = await self.data_manager.get_user_reels(
                user_id, since=yesterday, limit=100
            )
            
            if len(recent_reels) < 3:
                return None
            
            # Analyze patterns
            insights = []
            
            # 1. Top-rated content
            high_rated = [r for r in recent_reels if r.get('rating', 0) >= 4]
            if high_rated:
                insights.append(f"🔥 **Top Rated**: {len(high_rated)} reels you loved")
            
            # 2. Most engaging tags
            all_tags = []
            tag_ratings = {}
            for reel in recent_reels:
                if reel.get('tags') and reel.get('rating'):
                    for tag in reel['tags']:
                        all_tags.append(tag)
                        if tag not in tag_ratings:
                            tag_ratings[tag] = []
                        tag_ratings[tag].append(reel['rating'])
            
            if tag_ratings:
                # Find tags with highest average ratings
                best_tags = sorted(tag_ratings.items(), 
                                 key=lambda x: statistics.mean(x[1]), reverse=True)[:3]
                tag_text = ", ".join([f"#{tag} ({statistics.mean(ratings):.1f}★)" 
                                    for tag, ratings in best_tags])
                insights.append(f"✨ **Your Vibe**: {tag_text}")
            
            # 3. Content patterns
            content_analysis = self._analyze_content_patterns(recent_reels)
            if content_analysis.get('dominant_theme'):
                insights.append(f"🎭 **Theme**: {content_analysis['dominant_theme']}")
            
            # 4. Timing patterns
            time_pattern = self._analyze_viewing_times(recent_reels)
            if time_pattern:
                insights.append(f"⏰ **Peak Time**: {time_pattern}")
            
            # 5. Humor intelligence
            humor_reels = [r for r in recent_reels if r.get('tags') and 
                          any(tag in ['funny', 'meme', 'humor', 'comedy'] for tag in r['tags'])]
            if humor_reels:
                avg_humor_rating = statistics.mean([r.get('rating', 0) for r in humor_reels])
                insights.append(f"😂 **Humor Hit Rate**: {avg_humor_rating:.1f}/5 ({len(humor_reels)} reels)")
            
            # 6. Discovery insights
            new_creators = self._find_new_creators(recent_reels)
            if new_creators:
                insights.append(f"🔍 **New Discovers**: {len(new_creators)} fresh creators")
            
            # 7. Emotional journey
            emotion_trend = self._analyze_emotion_trend(recent_reels)
            if emotion_trend:
                insights.append(f"🎭 **Mood Journey**: {emotion_trend}")
            
            # 8. Cultural resonance
            cultural_hits = [r for r in recent_reels if r.get('tags') and
                           any(tag in ['indian', 'desi', 'bollywood', 'relatable'] for tag in r['tags'])]
            if cultural_hits:
                insights.append(f"🇮🇳 **Cultural Connect**: {len(cultural_hits)} desi vibes")
            
            # 9. Creative inspiration potential
            creative_score = self._calculate_creative_potential(recent_reels)
            if creative_score > 0:
                insights.append(f"💡 **Creative Fuel**: {creative_score:.1f}/10 inspiration level")
            
            # 10. Tomorrow's recommendation
            recommendation = self._generate_tomorrow_rec(recent_reels)
            if recommendation:
                insights.append(f"🔮 **Tomorrow**: {recommendation}")
            
            # Format final report
            if insights:
                header = f"📊 **Daily Top-10 Insights** - {datetime.now().strftime('%B %d, %Y')}\n"
                numbered_insights = [f"{i+1}. {insight}" for i, insight in enumerate(insights[:10])]
                footer = "\n🚀 Keep building your creative DNA!"
                
                return header + "\n".join(numbered_insights) + footer
            
            return None
            
        except Exception as e:
            logger.error(f"Error generating daily top-10: {e}")
            return None
    
    def _analyze_viewing_times(self, reels: List[Dict]) -> Optional[str]:
        """Analyze when user watches content most"""
        try:
            hours = []
            for reel in reels:
                if reel.get('timestamp'):
                    dt = datetime.fromisoformat(reel['timestamp'].replace('Z', '+00:00'))
                    hours.append(dt.hour)
            
            if not hours:
                return None
            
            # Find most common hour
            hour_counts = Counter(hours)
            peak_hour = hour_counts.most_common(1)[0][0]
            
            # Convert to readable time
            if 6 <= peak_hour < 12:
                return "Morning scrolls ☀️"
            elif 12 <= peak_hour < 17:
                return "Afternoon breaks ☕"
            elif 17 <= peak_hour < 21:
                return "Evening unwind 🌆"
            else:
                return "Night owl sessions 🌙"
                
        except Exception:
            return None
    
    def _find_new_creators(self, reels: List[Dict]) -> List[str]:
        """Find new creators user discovered"""
        creators = set()
        for reel in reels:
            if reel.get('forwarded_from'):
                creators.add(reel['forwarded_from'])
        return list(creators)
    
    def _analyze_emotion_trend(self, reels: List[Dict]) -> Optional[str]:
        """Analyze emotional journey through ratings"""
        try:
            rated_reels = [(r.get('timestamp'), r.get('rating')) 
                          for r in reels if r.get('rating') and r.get('timestamp')]
            
            if len(rated_reels) < 3:
                return None
            
            # Sort by time
            rated_reels.sort(key=lambda x: x[0])
            ratings = [r[1] for r in rated_reels]
            
            # Analyze trend
            first_half = ratings[:len(ratings)//2]
            second_half = ratings[len(ratings)//2:]
            
            first_avg = statistics.mean(first_half)
            second_avg = statistics.mean(second_half)
            
            if second_avg > first_avg + 0.5:
                return "Improving vibes 📈"
            elif first_avg > second_avg + 0.5:
                return "Started strong 📉"
            else:
                return "Steady mood 😌"
                
        except Exception:
            return None
    
    def _calculate_creative_potential(self, reels: List[Dict]) -> float:
        """Calculate how much creative inspiration user got"""
        try:
            creative_tags = ['art', 'creative', 'inspiring', 'educational', 'deep', 'motivational']
            creative_reels = []
            
            for reel in reels:
                if reel.get('tags'):
                    for tag in reel['tags']:
                        if tag.lower() in creative_tags and reel.get('rating', 0) >= 3:
                            creative_reels.append(reel)
                            break
            
            # Base score on count and ratings
            if not creative_reels:
                return 0
            
            avg_rating = statistics.mean([r.get('rating', 0) for r in creative_reels])
            count_factor = min(len(creative_reels) / 5, 1)  # Max factor at 5 reels
            
            return avg_rating * 2 * count_factor  # Scale to 0-10
            
        except Exception:
            return 0
    
    def _generate_tomorrow_rec(self, reels: List[Dict]) -> Optional[str]:
        """Generate recommendation for tomorrow based on patterns"""
        try:
            # Find what user liked most
            high_rated = [r for r in reels if r.get('rating', 0) >= 4]
            
            if not high_rated:
                return "Try rating content to get personalized recommendations"
            
            # Get most liked tags
            all_tags = []
            for reel in high_rated:
                if reel.get('tags'):
                    all_tags.extend(reel['tags'])
            
            if not all_tags:
                return "Add tags to get better recommendations"
            
            top_tag = Counter(all_tags).most_common(1)[0][0]
            
            recommendations = {
                'funny': "Explore more comedy creators for your humor fix",
                'deep': "Look for philosophical and thought-provoking content",
                'motivational': "Find inspiring content to fuel your goals",
                'relatable': "Seek authentic, everyday life content",
                'music': "Discover new artists and trending songs",
                'art': "Explore creative and artistic content",
                'dance': "Find trending dance moves and performances"
            }
            
            return recommendations.get(top_tag, f"More #{top_tag} content might hit your vibe")
            
        except Exception:
            return None
