#!/usr/bin/env python3
"""
Quick Instagram Scraper Test for chauhan__abhee
"""

from instagram_scraper import BhoolaInstagramScraper

def main():
    username = "chauhan__abhee"
    print(f"🚀 Starting Instagram analysis for @{username}")
    
    scraper = BhoolaInstagramScraper(username)
    
    # Test the scraper with minimal posts first
    data = scraper.scrape_own_profile(max_posts=5)
    
    if "error" in data:
        print(f"❌ Error: {data['error']}")
    else:
        posts_count = len(data.get('posts', []))
        print(f"✅ Successfully analyzed {posts_count} posts!")
        print(f"📊 Total followers: {data.get('followers', 'N/A')}")
        print(f"📱 Total posts: {data.get('posts_count', 'N/A')}")
        
        if posts_count > 0:
            print(f"🎯 Sample post analysis:")
            for i, post in enumerate(data['posts'][:2]):
                print(f"  Post {i+1}: {post.get('likes', 0)} likes, {post.get('comments_count', 0)} comments")

if __name__ == "__main__":
    main()
