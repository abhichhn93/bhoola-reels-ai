#!/usr/bin/env python3
"""
BhoolaReelsAI Safety Configuration
Additional safety measures for Instagram scraping
"""

import json
import hashlib
from datetime import datetime
from pathlib import Path

class BhoolaSafetyConfig:
    """Enhanced safety configuration for Instagram scraping"""
    
    def __init__(self):
        self.config = {
            "safety_settings": {
                "own_account_only": True,
                "rate_limiting": {
                    "min_delay_between_posts": 3,  # seconds
                    "max_delay_between_posts": 10,
                    "exponential_backoff": True,
                    "daily_post_limit": 100,
                    "hourly_post_limit": 20
                },
                "no_automation": {
                    "no_auto_likes": True,
                    "no_auto_comments": True,
                    "no_auto_follows": True,
                    "no_auto_posting": True,
                    "read_only_mode": True
                },
                "privacy_protection": {
                    "anonymize_friend_names": True,
                    "hash_usernames": True,
                    "local_storage_only": True,
                    "no_cloud_upload": True,
                    "encrypted_storage": True
                },
                "content_ethics": {
                    "own_content_only": True,
                    "no_commercialization": True,
                    "respect_others_privacy": True,
                    "no_redistribution": True
                }
            },
            "emergency_protocols": {
                "kill_switch_triggers": [
                    "rate_limit_exceeded",
                    "account_blocked",
                    "suspicious_activity_detected",
                    "login_failure",
                    "ip_blocked"
                ],
                "lockout_durations": {
                    "rate_limit": 24,  # hours
                    "blocked": 48,
                    "suspicious": 72,
                    "login_fail": 6
                }
            }
        }
    
    def save_config(self, config_path: str):
        """Save safety configuration"""
        with open(config_path, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def anonymize_username(self, username: str) -> str:
        """Create anonymous hash of username"""
        return hashlib.sha256(username.encode()).hexdigest()[:8]

def create_safety_config():
    """Create safety configuration file"""
    config = BhoolaSafetyConfig()
    config.save_config("safety_config.json")
    print("✅ Safety configuration created")

if __name__ == "__main__":
    create_safety_config()
