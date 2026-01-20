"""
Data Manager for BhoolaVibes Tracker
Handles data storage, retrieval, and organization
"""

import asyncio
import json
import logging
import os
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import hashlib

logger = logging.getLogger(__name__)

class DataManager:
    """Manages all data operations for the BhoolaVibes Tracker"""
    
    def __init__(self, storage_path: str = "data/"):
        self.storage_path = storage_path
        self.analyzer_manager = None  # Will be set by main.py
        self.ensure_directories()
    
    def ensure_directories(self):
        """Create necessary directories"""
        directories = [
            self.storage_path,
            f"{self.storage_path}reels/",
            f"{self.storage_path}users/",
            f"{self.storage_path}ratings/",
            f"{self.storage_path}insights/",
            "logs/"
        ]
        
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
    
    async def store_reel(self, user_id: int, video, message):
        """Store a reel and its metadata"""
        try:
            timestamp = datetime.now()
            reel_id = hashlib.md5(f"{user_id}_{video.file_id}_{timestamp}".encode()).hexdigest()
            
            # Create reel metadata
            reel_data = {
                "reel_id": reel_id,
                "user_id": user_id,
                "video_file_id": video.file_id,
                "timestamp": timestamp.isoformat(),
                "duration": video.duration if hasattr(video, 'duration') else None,
                "file_size": video.file_size if hasattr(video, 'file_size') else None,
                "width": video.width if hasattr(video, 'width') else None,
                "height": video.height if hasattr(video, 'height') else None,
                "caption": message.caption if message.caption else None,
                "forwarded_from": message.forward_from.username if message.forward_from else None,
                "analysis_status": "pending"
            }
            
            # Save reel metadata
            reel_file = f"{self.storage_path}reels/{reel_id}.json"
            with open(reel_file, 'w', encoding='utf-8') as f:
                json.dump(reel_data, f, indent=2, ensure_ascii=False)
            
            # Update user's reel list
            await self._add_reel_to_user(user_id, reel_id)
            
            logger.info(f"Stored reel {reel_id} for user {user_id}")
            return reel_id
            
        except Exception as e:
            logger.error(f"Error storing reel: {e}")
            raise
    
    async def store_rating(self, user_id: int, video_id: str, rating: int):
        """Store a user's rating for a reel"""
        try:
            # Find the reel by video_id (file_id)
            reel_id = await self._find_reel_by_video_id(user_id, video_id)
            if not reel_id:
                logger.error(f"Reel not found for video_id: {video_id}")
                return
            
            # Load existing reel data
            reel_file = f"{self.storage_path}reels/{reel_id}.json"
            with open(reel_file, 'r', encoding='utf-8') as f:
                reel_data = json.load(f)
            
            # Add rating
            reel_data['rating'] = rating
            reel_data['rated_at'] = datetime.now().isoformat()
            
            # Save updated reel data
            with open(reel_file, 'w', encoding='utf-8') as f:
                json.dump(reel_data, f, indent=2, ensure_ascii=False)
            
            # Update user stats
            await self._update_user_stats(user_id, rating)
            
            logger.info(f"Stored rating {rating} for reel {reel_id}")
            
        except Exception as e:
            logger.error(f"Error storing rating: {e}")
            raise
    
    async def store_tags(self, user_id: int, video_id: str, tags: List[str]):
        """Store tags for a reel"""
        try:
            reel_id = await self._find_reel_by_video_id(user_id, video_id)
            if not reel_id:
                return
            
            # Load existing reel data
            reel_file = f"{self.storage_path}reels/{reel_id}.json"
            with open(reel_file, 'r', encoding='utf-8') as f:
                reel_data = json.load(f)
            
            # Add tags
            reel_data['tags'] = tags
            reel_data['tagged_at'] = datetime.now().isoformat()
            
            # Save updated reel data
            with open(reel_file, 'w', encoding='utf-8') as f:
                json.dump(reel_data, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Stored tags {tags} for reel {reel_id}")
            
        except Exception as e:
            logger.error(f"Error storing tags: {e}")
            raise
    
    async def analyze_reel(self, user_id: int, video_id: str):
        """Trigger analysis for a reel"""
        try:
            reel_id = await self._find_reel_by_video_id(user_id, video_id)
            if not reel_id:
                return
            
            # Load reel data
            reel_file = f"{self.storage_path}reels/{reel_id}.json"
            with open(reel_file, 'r', encoding='utf-8') as f:
                reel_data = json.load(f)
            
            # Run analysis using analyzer manager if available
            if self.analyzer_manager:
                analysis_results = await self.analyzer_manager.analyze_reel(reel_data)
            else:
                # Fallback to basic analysis
                analysis_results = {
                    "timestamp": datetime.now().isoformat(),
                    "analyzers_run": ["basic"],
                    "analysis_results": {
                        "basic": {
                            "basic_metadata": {
                                "duration": reel_data.get('duration'),
                                "file_size": reel_data.get('file_size'),
                                "dimensions": f"{reel_data.get('width')}x{reel_data.get('height')}"
                            },
                            "user_feedback": {
                                "rating": reel_data.get('rating'),
                                "tags": reel_data.get('tags', [])
                            }
                        }
                    }
                }
            
            # Update reel with analysis
            reel_data['analysis'] = analysis_results
            reel_data['analysis_status'] = "completed"
            
            with open(reel_file, 'w', encoding='utf-8') as f:
                json.dump(reel_data, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Analyzed reel {reel_id}")
            
        except Exception as e:
            logger.error(f"Error analyzing reel: {e}")
            raise
    
    async def get_user_stats(self, user_id: int) -> Dict[str, Any]:
        """Get user statistics"""
        try:
            user_file = f"{self.storage_path}users/{user_id}.json"
            
            if not os.path.exists(user_file):
                return {
                    "total_reels": 0,
                    "avg_rating": 0,
                    "top_tags": [],
                    "days_active": 0,
                    "this_week": 0,
                    "recent_activity": "No activity yet"
                }
            
            with open(user_file, 'r', encoding='utf-8') as f:
                user_data = json.load(f)
            
            # Calculate stats
            reels = user_data.get('reels', [])
            rated_reels = []
            all_tags = []
            
            for reel_id in reels:
                reel_file = f"{self.storage_path}reels/{reel_id}.json"
                if os.path.exists(reel_file):
                    with open(reel_file, 'r', encoding='utf-8') as f:
                        reel_data = json.load(f)
                        if reel_data.get('rating'):
                            rated_reels.append(reel_data)
                        if reel_data.get('tags'):
                            all_tags.extend(reel_data['tags'])
            
            # Calculate average rating
            avg_rating = sum(r['rating'] for r in rated_reels) / len(rated_reels) if rated_reels else 0
            
            # Get top tags
            tag_counts = {}
            for tag in all_tags:
                tag_counts[tag] = tag_counts.get(tag, 0) + 1
            top_tags = sorted(tag_counts.keys(), key=lambda x: tag_counts[x], reverse=True)
            
            # Calculate days active
            if rated_reels:
                first_date = min(datetime.fromisoformat(r['timestamp'].replace('Z', '+00:00')) for r in rated_reels)
                days_active = (datetime.now() - first_date.replace(tzinfo=None)).days + 1
            else:
                days_active = 0
            
            # This week count
            week_ago = datetime.now() - timedelta(days=7)
            this_week = sum(1 for r in rated_reels 
                          if datetime.fromisoformat(r['timestamp'].replace('Z', '+00:00')).replace(tzinfo=None) > week_ago)
            
            # Recent activity
            if rated_reels:
                latest = max(rated_reels, key=lambda x: x['timestamp'])
                recent_activity = f"Last rated: {'⭐' * latest['rating']} ({latest.get('tags', ['No tags'])[0] if latest.get('tags') else 'No tags'})"
            else:
                recent_activity = "No ratings yet"
            
            return {
                "total_reels": len(reels),
                "avg_rating": avg_rating,
                "top_tags": top_tags,
                "days_active": days_active,
                "this_week": this_week,
                "recent_activity": recent_activity
            }
            
        except Exception as e:
            logger.error(f"Error getting user stats: {e}")
            return {"error": str(e)}
    
    async def get_user_reels(self, user_id: int, limit: int = 50, since: datetime = None) -> List[Dict]:
        """Get user's reels with optional time filtering"""
        try:
            user_file = f"{self.storage_path}users/{user_id}.json"
            
            if not os.path.exists(user_file):
                return []
            
            with open(user_file, 'r', encoding='utf-8') as f:
                user_data = json.load(f)
            
            reel_ids = user_data.get('reels', [])
            reels = []
            
            for reel_id in reel_ids[-limit:]:  # Get most recent
                reel_file = f"{self.storage_path}reels/{reel_id}.json"
                
                if os.path.exists(reel_file):
                    with open(reel_file, 'r', encoding='utf-8') as f:
                        reel_data = json.load(f)
                    
                    # Filter by time if specified
                    if since:
                        reel_time = datetime.fromisoformat(reel_data['timestamp'])
                        if reel_time < since:
                            continue
                    
                    reels.append(reel_data)
            
            # Sort by timestamp, most recent first
            reels.sort(key=lambda x: x['timestamp'], reverse=True)
            return reels
            
        except Exception as e:
            logger.error(f"Error getting user reels: {e}")
            return []
    
    async def _find_reel_by_video_id(self, user_id: int, video_id: str) -> Optional[str]:
        """Find reel ID by video file ID"""
        try:
            user_file = f"{self.storage_path}users/{user_id}.json"
            
            if not os.path.exists(user_file):
                return None
            
            with open(user_file, 'r', encoding='utf-8') as f:
                user_data = json.load(f)
            
            for reel_id in user_data.get('reels', []):
                reel_file = f"{self.storage_path}reels/{reel_id}.json"
                if os.path.exists(reel_file):
                    with open(reel_file, 'r', encoding='utf-8') as f:
                        reel_data = json.load(f)
                        if reel_data.get('video_file_id') == video_id:
                            return reel_id
            
            return None
            
        except Exception as e:
            logger.error(f"Error finding reel by video ID: {e}")
            return None
    
    async def _add_reel_to_user(self, user_id: int, reel_id: str):
        """Add reel to user's list"""
        user_file = f"{self.storage_path}users/{user_id}.json"
        
        if os.path.exists(user_file):
            with open(user_file, 'r', encoding='utf-8') as f:
                user_data = json.load(f)
        else:
            user_data = {
                "user_id": user_id,
                "created_at": datetime.now().isoformat(),
                "reels": [],
                "total_ratings": 0,
                "rating_sum": 0
            }
        
        user_data['reels'].append(reel_id)
        user_data['last_activity'] = datetime.now().isoformat()
        
        with open(user_file, 'w', encoding='utf-8') as f:
            json.dump(user_data, f, indent=2, ensure_ascii=False)
    
    async def _update_user_stats(self, user_id: int, rating: int):
        """Update user statistics after rating"""
        user_file = f"{self.storage_path}users/{user_id}.json"
        
        with open(user_file, 'r', encoding='utf-8') as f:
            user_data = json.load(f)
        
        user_data['total_ratings'] = user_data.get('total_ratings', 0) + 1
        user_data['rating_sum'] = user_data.get('rating_sum', 0) + rating
        user_data['avg_rating'] = user_data['rating_sum'] / user_data['total_ratings']
        
        with open(user_file, 'w', encoding='utf-8') as f:
            json.dump(user_data, f, indent=2, ensure_ascii=False)
    
    async def get_active_users(self) -> List[int]:
        """Get list of active user IDs"""
        try:
            users = []
            users_dir = f"{self.storage_path}users/"
            
            if os.path.exists(users_dir):
                for filename in os.listdir(users_dir):
                    if filename.endswith('.json'):
                        user_id = int(filename.replace('.json', ''))
                        users.append(user_id)
            
            return users
            
        except Exception as e:
            logger.error(f"Error getting active users: {e}")
            return []
    
    async def backup_data(self, backup_path: str = None):
        """Create backup of all data"""
        try:
            if not backup_path:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                backup_path = f"backups/bhoola_backup_{timestamp}"
            
            import shutil
            os.makedirs(backup_path, exist_ok=True)
            
            # Copy data directory
            if os.path.exists(self.storage_path):
                shutil.copytree(self.storage_path, f"{backup_path}/data")
            
            # Copy logs
            if os.path.exists("logs"):
                shutil.copytree("logs", f"{backup_path}/logs")
            
            logger.info(f"Backup created at {backup_path}")
            return backup_path
            
        except Exception as e:
            logger.error(f"Backup failed: {e}")
            return None
