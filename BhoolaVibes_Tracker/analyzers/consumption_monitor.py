"""
Passive Consumption Monitor for BhoolaVibes Tracker
Monitors Instagram activity patterns and consumption behaviors
"""

import asyncio
import json
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Set
import psutil
import subprocess
import time
from dataclasses import dataclass

logger = logging.getLogger(__name__)

@dataclass
class ConsumptionSession:
    """Represents a single Instagram consumption session"""
    start_time: datetime
    end_time: Optional[datetime]
    duration_minutes: float
    app_switches: int
    peak_activity_window: str  # morning, afternoon, evening, night
    session_type: str  # focused, scattered, background

class ConsumptionMonitor:
    """Monitors passive Instagram consumption patterns"""
    
    def __init__(self, config_manager, data_manager):
        self.config = config_manager
        self.data_manager = data_manager
        self.is_monitoring = False
        self.current_session = None
        self.daily_sessions = []
        self.last_instagram_check = None
        
        # Monitoring settings
        self.check_interval = 30  # seconds
        self.min_session_duration = 0.5  # minutes
        self.max_idle_time = 120  # seconds before session ends
        
    async def start_monitoring(self):
        """Start passive consumption monitoring"""
        if self.is_monitoring:
            logger.warning("Monitoring already active")
            return
            
        self.is_monitoring = True
        logger.info("🔍 Starting passive consumption monitoring...")
        
        try:
            await self._monitoring_loop()
        except Exception as e:
            logger.error(f"❌ Monitoring error: {e}")
        finally:
            self.is_monitoring = False
    
    async def stop_monitoring(self):
        """Stop passive consumption monitoring"""
        self.is_monitoring = False
        if self.current_session:
            await self._end_current_session()
        logger.info("⏹️ Stopped consumption monitoring")
    
    async def _monitoring_loop(self):
        """Main monitoring loop"""
        while self.is_monitoring:
            try:
                instagram_active = await self._check_instagram_activity()
                
                if instagram_active:
                    await self._handle_instagram_active()
                else:
                    await self._handle_instagram_inactive()
                
                await asyncio.sleep(self.check_interval)
                
            except Exception as e:
                logger.error(f"Monitoring loop error: {e}")
                await asyncio.sleep(self.check_interval)
    
    async def _check_instagram_activity(self) -> bool:
        """Check if Instagram is currently active"""
        try:
            # Check for Instagram app in running processes
            instagram_processes = [
                "Instagram",
                "com.instagram.android",
                "Instagram.exe"
            ]
            
            for proc in psutil.process_iter(['pid', 'name']):
                try:
                    if any(ig_proc.lower() in proc.info['name'].lower() 
                          for ig_proc in instagram_processes):
                        return True
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
            
            # Alternative: Check browser tabs for instagram.com (macOS)
            try:
                result = subprocess.run([
                    'osascript', '-e',
                    '''
                    tell application "System Events"
                        set windowTitles to name of windows of (processes whose name is "Safari")
                        set chromeWindows to name of windows of (processes whose name is "Google Chrome")
                        return windowTitles & chromeWindows
                    end tell
                    '''
                ], capture_output=True, text=True, timeout=5)
                
                if result.returncode == 0:
                    window_titles = result.stdout.lower()
                    if "instagram" in window_titles:
                        return True
                        
            except subprocess.TimeoutExpired:
                pass
            except Exception as e:
                logger.debug(f"Browser check failed: {e}")
            
            return False
            
        except Exception as e:
            logger.error(f"Error checking Instagram activity: {e}")
            return False
    
    async def _handle_instagram_active(self):
        """Handle when Instagram is detected as active"""
        current_time = datetime.now()
        
        if not self.current_session:
            # Start new session
            self.current_session = ConsumptionSession(
                start_time=current_time,
                end_time=None,
                duration_minutes=0,
                app_switches=0,
                peak_activity_window=self._get_time_window(current_time),
                session_type="unknown"
            )
            logger.info(f"📱 New Instagram session started at {current_time.strftime('%H:%M')}")
        
        self.last_instagram_check = current_time
    
    async def _handle_instagram_inactive(self):
        """Handle when Instagram is not active"""
        if not self.current_session:
            return
        
        current_time = datetime.now()
        time_since_last_check = (current_time - self.last_instagram_check).total_seconds()
        
        # End session if idle too long
        if time_since_last_check > self.max_idle_time:
            await self._end_current_session()
    
    async def _end_current_session(self):
        """End the current consumption session"""
        if not self.current_session:
            return
        
        current_time = datetime.now()
        self.current_session.end_time = current_time
        
        # Calculate duration
        duration = (current_time - self.current_session.start_time).total_seconds() / 60
        self.current_session.duration_minutes = duration
        
        # Only save sessions longer than minimum duration
        if duration >= self.min_session_duration:
            # Classify session type
            self.current_session.session_type = self._classify_session(self.current_session)
            
            # Add to daily sessions
            self.daily_sessions.append(self.current_session)
            
            # Save to data manager
            await self._save_session(self.current_session)
            
            logger.info(f"✅ Session ended: {duration:.1f} min ({self.current_session.session_type})")
        
        self.current_session = None
    
    def _get_time_window(self, timestamp: datetime) -> str:
        """Classify time into windows"""
        hour = timestamp.hour
        
        if 5 <= hour < 12:
            return "morning"
        elif 12 <= hour < 17:
            return "afternoon"
        elif 17 <= hour < 22:
            return "evening"
        else:
            return "night"
    
    def _classify_session(self, session: ConsumptionSession) -> str:
        """Classify session type based on patterns"""
        duration = session.duration_minutes
        
        if duration < 2:
            return "quick_check"
        elif duration < 10:
            return "casual_browsing"
        elif duration < 30:
            return "focused_session"
        else:
            return "deep_dive"
    
    async def _save_session(self, session: ConsumptionSession):
        """Save session data to storage"""
        try:
            session_data = {
                "timestamp": session.start_time.isoformat(),
                "type": "consumption_session",
                "data": {
                    "start_time": session.start_time.isoformat(),
                    "end_time": session.end_time.isoformat() if session.end_time else None,
                    "duration_minutes": session.duration_minutes,
                    "app_switches": session.app_switches,
                    "peak_activity_window": session.peak_activity_window,
                    "session_type": session.session_type
                }
            }
            
            # Save to daily consumption log
            await self.data_manager.save_consumption_session(session_data)
            
        except Exception as e:
            logger.error(f"Error saving session: {e}")
    
    async def get_daily_consumption_summary(self, date: Optional[datetime] = None) -> Dict[str, Any]:
        """Generate daily consumption summary"""
        if date is None:
            date = datetime.now().date()
        
        try:
            sessions = await self.data_manager.get_consumption_sessions(date)
            
            if not sessions:
                return {
                    "date": date.isoformat(),
                    "total_sessions": 0,
                    "total_time_minutes": 0,
                    "avg_session_length": 0,
                    "peak_windows": [],
                    "session_types": {}
                }
            
            # Analyze sessions
            total_time = sum(s['data']['duration_minutes'] for s in sessions)
            avg_session = total_time / len(sessions) if sessions else 0
            
            # Count session types
            session_types = {}
            for session in sessions:
                stype = session['data']['session_type']
                session_types[stype] = session_types.get(stype, 0) + 1
            
            # Find peak windows
            windows = [s['data']['peak_activity_window'] for s in sessions]
            peak_windows = [window for window, count in 
                          sorted([(w, windows.count(w)) for w in set(windows)], 
                                key=lambda x: x[1], reverse=True)][:3]
            
            return {
                "date": date.isoformat(),
                "total_sessions": len(sessions),
                "total_time_minutes": round(total_time, 1),
                "avg_session_length": round(avg_session, 1),
                "peak_windows": peak_windows,
                "session_types": session_types,
                "longest_session": max(s['data']['duration_minutes'] for s in sessions),
                "first_session": min(s['data']['start_time'] for s in sessions),
                "last_session": max(s['data']['start_time'] for s in sessions)
            }
            
        except Exception as e:
            logger.error(f"Error generating consumption summary: {e}")
            return {}
    
    async def get_weekly_trends(self) -> Dict[str, Any]:
        """Analyze weekly consumption trends"""
        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=7)
        
        weekly_data = []
        for i in range(7):
            date = start_date + timedelta(days=i)
            daily_summary = await self.get_daily_consumption_summary(date)
            weekly_data.append(daily_summary)
        
        # Calculate trends
        total_time_week = sum(d.get('total_time_minutes', 0) for d in weekly_data)
        avg_daily_time = total_time_week / 7
        
        # Find patterns
        most_active_day = max(weekly_data, key=lambda d: d.get('total_time_minutes', 0))
        least_active_day = min(weekly_data, key=lambda d: d.get('total_time_minutes', 0))
        
        return {
            "week_start": start_date.isoformat(),
            "week_end": end_date.isoformat(),
            "total_time_week": round(total_time_week, 1),
            "avg_daily_time": round(avg_daily_time, 1),
            "most_active_day": most_active_day,
            "least_active_day": least_active_day,
            "daily_breakdown": weekly_data
        }
