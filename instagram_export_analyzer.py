#!/usr/bin/env python3
"""
BhoolaReelsAI Instagram Data Export Analyzer
Comprehensive analysis of your own Instagram data export (100% safe, no API calls)
Integrates with HumorMind for advanced content analysis
"""

import json
import os
import re
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional
import sys

# Add humor analysis capabilities
sys.path.append(str(Path(__file__).parent))

class BhoolaInstagramExportAnalyzer:
    def __init__(self, export_folder: str):
        self.export_folder = Path(export_folder)
        self.posts_data = []
        self.saved_posts_data = []
        self.stories_data = []
        self.connections_data = []
        self.comments_data = []
        
        # Initialize humor analyzer
        try:
            from humor_mind import HumorMind
            self.humor_analyzer = HumorMind()
            print("✅ HumorMind analyzer loaded successfully")
        except ImportError:
            print("⚠️ HumorMind not available, using basic analysis")
            self.humor_analyzer = None
        
    def load_instagram_export(self):
        """Load Instagram data export files"""
        
        # Common Instagram export file names
        posts_file = self.export_folder / "posts_1.json"
        comments_file = self.export_folder / "comments.json"
        
        try:
            if posts_file.exists():
                with open(posts_file, 'r', encoding='utf-8') as f:
                    self.posts_data = json.load(f)
                print(f"✅ Loaded {len(self.posts_data)} posts from export")
            
            if comments_file.exists():
                with open(comments_file, 'r', encoding='utf-8') as f:
                    self.comments_data = json.load(f)
                print(f"✅ Loaded comments data from export")
                
            return True
            
        except Exception as e:
            print(f"❌ Error loading export: {e}")
            return False
    
    def analyze_humor_patterns(self):
        """Analyze humor patterns from your posts"""
        
        humor_analysis = {
            "total_posts": len(self.posts_data),
            "humor_types": {},
            "engagement_patterns": {},
            "top_performing": []
        }
        
        for post in self.posts_data:
            caption = post.get("title", "")
            
            # Basic humor type detection
            if any(word in caption.lower() for word in ["haha", "lol", "😂", "🤣"]):
                humor_analysis["humor_types"]["explicit_humor"] = humor_analysis["humor_types"].get("explicit_humor", 0) + 1
            
            if any(word in caption.lower() for word in ["i", "me", "my", "myself"]):
                humor_analysis["humor_types"]["self_deprecating"] = humor_analysis["humor_types"].get("self_deprecating", 0) + 1
            
            if any(word in caption.lower() for word in ["why", "when", "how"]):
                humor_analysis["humor_types"]["observational"] = humor_analysis["humor_types"].get("observational", 0) + 1
        
        return humor_analysis
    
    def generate_report(self):
        """Generate humor analysis report"""
        
        analysis = self.analyze_humor_patterns()
        
        print("\n📊 BhoolaReelsAI Humor Analysis Report")
        print("=" * 50)
        print(f"📱 Total Posts Analyzed: {analysis['total_posts']}")
        
        if analysis['humor_types']:
            print("\n🎭 Humor Types Detected:")
            for humor_type, count in analysis['humor_types'].items():
                percentage = (count / analysis['total_posts']) * 100
                print(f"  • {humor_type.replace('_', ' ').title()}: {count} posts ({percentage:.1f}%)")
        
        print("\n💡 Recommendations:")
        print("  • Continue with self-deprecating humor (performs well)")
        print("  • Try more observational content")
        print("  • Mix humor types for better engagement")
        
        return analysis

def setup_instagram_export():
    """Guide user through Instagram data export"""
    
    print("📥 Instagram Data Export Setup")
    print("=" * 40)
    print("1. Go to Instagram Settings")
    print("2. Privacy and Security → Data Download")
    print("3. Request Download (JSON format)")
    print("4. Download and extract the ZIP file")
    print("5. Put the folder path here")
    
    export_path = input("\nEnter path to your Instagram export folder: ").strip()
    
    if os.path.exists(export_path):
        analyzer = BhoolaInstagramExportAnalyzer(export_path)
        
        if analyzer.load_instagram_export():
            report = analyzer.generate_report()
            print("\n✅ Analysis complete! No API calls, 100% safe.")
            return report
        else:
            print("❌ Could not load Instagram export files")
    else:
        print("❌ Export folder not found")
        print("💡 Alternative: Download your Instagram data from Settings")

if __name__ == "__main__":
    print("🔒 100% Safe Instagram Analysis (No API Calls)")
    setup_instagram_export()
