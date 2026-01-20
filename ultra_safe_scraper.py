#!/usr/bin/env python3
"""
Ultra-Safe Instagram Scraper
Even more conservative settings to avoid detection
"""

from instagram_scraper import BhoolaInstagramScraper
import time

def ultra_safe_scrape():
    """Ultra-conservative Instagram scraping"""
    
    username = "chauhan__abhee"
    print("🐌 Ultra-Safe Instagram Scraping Mode")
    print("Settings: 10-20s delays, max 5 posts, extra safety")
    
    # Create scraper with ultra-safe settings
    scraper = BhoolaInstagramScraper(username)
    
    # Override with ultra-conservative settings
    scraper.safety_config["safety_settings"]["rate_limiting"] = {
        "min_delay_between_posts": 10,  # Slower
        "max_delay_between_posts": 20,  # Much slower
        "daily_post_limit": 10,         # Much lower
        "hourly_post_limit": 5          # Very low
    }
    
    print("⏱️ Using ultra-safe delays: 10-20 seconds between posts")
    print("📊 Limiting to 5 posts maximum")
    print("🔒 Maximum safety mode active")
    
    # Wait a bit before starting
    print("⏳ Waiting 30 seconds before starting...")
    time.sleep(30)
    
    # Scrape with ultra-safe settings
    data = scraper.scrape_own_profile(max_posts=5)
    
    if "error" in data:
        print(f"❌ Still blocked: {data['error']}")
        print("💡 Instagram needs more time. Try again in 1-2 hours.")
    else:
        print(f"✅ Success! Analyzed {len(data.get('posts', []))} posts safely")

if __name__ == "__main__":
    ultra_safe_scrape()
