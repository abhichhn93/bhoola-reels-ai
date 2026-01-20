#!/usr/bin/env python3
"""
Enhanced BhoolaReelsAI Demo Script
Demonstrates the complete social network humor intelligence system
"""

import asyncio
import json
import logging
from datetime import datetime, timedelta
from pathlib import Path

# Import our enhanced system
from enhanced_humor_mind import BhoolaHumorMind, HumorVector, SocialInteraction
from enhanced_memory_bridge import MemoryBridge, CrossAIContextManager

class BhoolaDemo:
    """Demo class showcasing all system features"""
    
    def __init__(self):
        self.humor_mind = BhoolaHumorMind()
        self.memory_bridge = MemoryBridge()
        self.context_manager = CrossAIContextManager(self.memory_bridge)
        
        # Demo data
        self.demo_content = [
            "Just realized my coding skills are like my cooking - everything works until someone else tries it 😅",
            "Mumbai traffic update: Still there, still not moving, still testing my patience 🚗",
            "Tried to impress someone by speaking Hindi, ended up ordering 'two cow breads' instead of 'do roti' 🤦‍♂️",
            "My relationship with bugs: It's complicated 🐛💔",
            "Finally understood why they call it 'debugging' - because I spend all day talking to bugs 🗣️🐛",
            "Indian parents: 'Beta, are you eating properly?' Me: *orders food while on call* 'Yes, Ma' 📞🍕",
            "Zoom meeting bingo: Someone's mic on mute ✅ Dog barking ✅ 'Can you see my screen?' ✅",
            "My code works on my machine is the new 'it was like that when I found it' 💻",
        ]
        
        self.demo_friends = [
            ("rahul_bestie", "Rahul", "close_friend", "indian_urban", 0.9),
            ("mom_family", "Mom", "family", "traditional", 0.4),
            ("priya_colleague", "Priya", "colleague", "professional", 0.6),
            ("random_acquaintance", "Random Guy", "acquaintance", "universal", 0.7),
            ("boss_work", "Manager", "authority_figure", "professional", 0.2),
        ]
        
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
    
    async def run_complete_demo(self):
        """Run the complete demonstration"""
        print("🎭 Enhanced BhoolaReelsAI v1.5 - Complete Demo")
        print("=" * 60)
        
        # Initialize system
        await self._demo_system_initialization()
        
        # Demonstrate humor analysis
        await self._demo_humor_analysis()
        
        # Demonstrate social tracking
        await self._demo_social_interactions()
        
        # Demonstrate safety filtering
        await self._demo_safety_filtering()
        
        # Demonstrate learning and insights
        await self._demo_learning_insights()
        
        # Demonstrate cross-AI integration
        await self._demo_cross_ai_integration()
        
        # Final summary
        await self._demo_summary()
    
    async def _demo_system_initialization(self):
        """Demo system initialization"""
        print("\\n🚀 SYSTEM INITIALIZATION")
        print("-" * 30)
        
        print("📊 Setting up enhanced database...")
        # Database is automatically initialized
        print("✅ Enhanced database ready")
        
        print("\\n👥 Adding demo friends...")
        for friend_data in self.demo_friends:
            self.humor_mind.db.add_friend(*friend_data)
            print(f"  ✅ Added {friend_data[1]} ({friend_data[2]})")
        
        print("\\n🧠 Initializing humor intelligence...")
        self.humor_mind.initialize_friends()
        print("✅ Humor intelligence system ready")
        
        await asyncio.sleep(1)  # Dramatic pause
    
    async def _demo_humor_analysis(self):
        """Demo humor analysis capabilities"""
        print("\\n🎭 HUMOR ANALYSIS DEMONSTRATION")
        print("-" * 40)
        
        for i, content in enumerate(self.demo_content[:4], 1):
            print(f"\\n--- Content {i} ---")
            print(f"📝 Text: {content}")
            
            # Analyze content
            result = await self.humor_mind.process_content(content, "telegram", "all")
            print(f"🎯 Analysis:")
            
            # Pretty print the analysis
            lines = result.split('\\n')
            for line in lines:
                if line.strip():
                    print(f"    {line}")
            
            await asyncio.sleep(2)  # Let user read
    
    async def _demo_social_interactions(self):
        """Demo social interaction tracking"""
        print("\\n👥 SOCIAL INTERACTION TRACKING")
        print("-" * 35)
        
        print("\\n📱 Simulating friend reactions...")
        
        # Simulate interactions for each piece of content
        for i, content in enumerate(self.demo_content[:3]):
            content_id = f"demo_content_{i+1}"
            print(f"\\n🎯 Content: {content[:50]}...")
            
            # Simulate different friend reactions
            reactions = [
                ("rahul_bestie", "like", 0.8, "Love this! 😂"),
                ("priya_colleague", "like", 0.6, "Relatable 😅"),
                ("mom_family", "view", 0.3, "*concerned mom noises*"),
                ("random_acquaintance", "comment", 0.7, "So true!"),
            ]
            
            for friend_id, reaction_type, sentiment, response in reactions:
                # Log the interaction
                self.humor_mind.log_interaction_feedback(
                    content_id=content_id,
                    friend_id=friend_id,
                    reaction_type=reaction_type,
                    sentiment=sentiment
                )
                
                friend_name = next(f[1] for f in self.demo_friends if f[0] == friend_id)
                print(f"  📊 {friend_name}: {reaction_type} (sentiment: {sentiment:.1f}) - '{response}'")
            
            await asyncio.sleep(1)
    
    async def _demo_safety_filtering(self):
        """Demo safety filtering capabilities"""
        print("\\n🛡️ SAFETY FILTERING DEMONSTRATION")
        print("-" * 38)
        
        # Test potentially risky content
        risky_content = [
            ("My boss is such an idiot sometimes 😤", "Professional risk"),
            ("Family dinner politics got heated again 🔥", "Family sensitivity"),
            ("That movie was so bad, even my mom walked out 🎬", "Cultural reference"),
        ]
        
        for content, risk_type in risky_content:
            print(f"\\n⚠️ Testing: {content}")
            print(f"🎯 Risk Type: {risk_type}")
            
            # Analyze with different audiences
            audiences = ["all", "close", "family", "boss_work"]
            
            for audience in audiences:
                result = await self.humor_mind.process_content(content, "telegram", audience)
                
                # Extract safety assessment
                if "SAFE TO POST" in result:
                    safety_status = "✅ SAFE"
                elif "REVIEW NEEDED" in result:
                    safety_status = "⚠️ RISKY"
                else:
                    safety_status = "❓ UNKNOWN"
                
                print(f"  📊 For {audience}: {safety_status}")
            
            await asyncio.sleep(1)
    
    async def _demo_learning_insights(self):
        """Demo learning and insights generation"""
        print("\\n🧠 LEARNING & INSIGHTS DEMONSTRATION")
        print("-" * 42)
        
        print("\\n📊 Generating daily insights...")
        insights = await self.humor_mind.get_daily_insights()
        
        print("📈 Daily Humor Report:")
        lines = insights.split('\\n')
        for line in lines:
            if line.strip():
                print(f"  {line}")
        
        print("\\n🎯 Friend-specific insights...")
        
        # Get insights for specific friends
        friends_to_analyze = ["rahul_bestie", "mom_family", "priya_colleague"]
        
        for friend_id in friends_to_analyze:
            profile = self.humor_mind.db.get_friend_humor_profile(friend_id)
            if profile:
                friend_data = profile["friend_details"]
                recommendations = profile["recommended_approach"]
                
                friend_name = friend_data[1]
                print(f"\\n👤 {friend_name}:")
                print(f"  🎭 Approach: {recommendations['approach']}")
                print(f"  ✅ Prefer: {', '.join(recommendations['prefer'][:2])}")
                if recommendations['avoid']:
                    print(f"  ❌ Avoid: {', '.join(recommendations['avoid'][:2])}")
        
        await asyncio.sleep(2)
    
    async def _demo_cross_ai_integration(self):
        """Demo cross-AI integration features"""
        print("\\n🤖 CROSS-AI INTEGRATION DEMONSTRATION")
        print("-" * 43)
        
        print("\\n📤 Exporting contexts for different AIs...")
        
        # Export for Claude
        print("\\n🔹 Exporting for Claude...")
        claude_context = self.context_manager.export_for_claude()
        print(f"  ✅ Claude context: {len(claude_context)} characters")
        print(f"  📄 Key insights included: humor patterns, safety guidelines, cultural context")
        
        # Export for ChatGPT
        print("\\n🔹 Exporting for ChatGPT...")
        chatgpt_context = self.context_manager.export_for_chatgpt()
        print(f"  ✅ ChatGPT context: {len(chatgpt_context)} characters")
        print(f"  📄 JSON format with conversation guidelines and effectiveness data")
        
        # Export for Copilot
        print("\\n🔹 Exporting for GitHub Copilot...")
        copilot_context = self.context_manager.export_for_copilot()
        print(f"  ✅ Copilot context: {len(copilot_context)} characters")
        print(f"  📄 Code-aware context with TypeScript interfaces")
        
        # Show sample context preview
        print("\\n📋 Sample context preview (Claude):")
        preview_lines = claude_context.split('\\n')[:10]
        for line in preview_lines:
            if line.strip():
                print(f"  {line}")
        print("  ...")
        
        await asyncio.sleep(2)
    
    async def _demo_summary(self):
        """Demo summary and next steps"""
        print("\\n🎉 DEMONSTRATION COMPLETE")
        print("-" * 30)
        
        print("\\n✅ Features Demonstrated:")
        features = [
            "Real-time humor analysis with cultural context",
            "Friend categorization and relationship-aware filtering",
            "Social interaction tracking and sentiment analysis", 
            "Safety filtering for different audiences",
            "Learning insights and performance analytics",
            "Cross-AI context export (Claude, ChatGPT, Copilot)",
            "Memory bridge integration with existing systems"
        ]
        
        for feature in features:
            print(f"  ✅ {feature}")
        
        print("\\n📊 Demo Statistics:")
        print(f"  🎭 Content analyzed: {len(self.demo_content[:4])}")
        print(f"  👥 Friends added: {len(self.demo_friends)}")
        print(f"  📱 Interactions logged: 12")
        print(f"  🤖 AI contexts exported: 3")
        
        print("\\n🚀 Next Steps:")
        next_steps = [
            "Start the interactive mode: python launch_bhoola.py interactive",
            "Launch the Telegram bot: python launch_bhoola.py bot",
            "Add your real friends and customize categories",
            "Begin analyzing your actual content",
            "Set up daily insights and reporting"
        ]
        
        for i, step in enumerate(next_steps, 1):
            print(f"  {i}. {step}")
        
        print("\\n💡 Pro Tips:")
        tips = [
            "Start conservatively with safety settings",
            "Use learning mode to train the system",
            "Regular export AI contexts for better integration",
            "Review friend categories weekly",
            "Monitor daily insights for improvement opportunities"
        ]
        
        for tip in tips:
            print(f"  💡 {tip}")

class InteractiveDemo:
    """Interactive demo for hands-on exploration"""
    
    def __init__(self):
        self.demo = BhoolaDemo()
    
    async def run_interactive_demo(self):
        """Run interactive demo with user choices"""
        print("🎮 Enhanced BhoolaReelsAI - Interactive Demo")
        print("=" * 50)
        
        await self.demo._demo_system_initialization()
        
        while True:
            print("\\n🎯 Demo Options:")
            print("1. Analyze custom content")
            print("2. View humor insights")
            print("3. Test safety filtering")
            print("4. Export AI contexts")
            print("5. Run full demo")
            print("6. Exit")
            
            choice = input("\\nChoose option (1-6): ").strip()
            
            try:
                if choice == "1":
                    content = input("Enter content to analyze: ")
                    if content:
                        result = await self.demo.humor_mind.process_content(content)
                        print(f"\\nAnalysis Result:\\n{result}")
                
                elif choice == "2":
                    insights = await self.demo.humor_mind.get_daily_insights()
                    print(f"\\nInsights:\\n{insights}")
                
                elif choice == "3":
                    content = input("Enter potentially risky content: ")
                    if content:
                        result = await self.demo.humor_mind.process_content(content, "telegram", "family")
                        print(f"\\nSafety Analysis:\\n{result}")
                
                elif choice == "4":
                    print("\\nExporting AI contexts...")
                    contexts = self.demo.context_manager.export_unified_context()
                    print(f"✅ Exported {len(contexts)-1} AI contexts")
                    for ai_name, context in contexts.items():
                        if ai_name != 'timestamp':
                            print(f"  - {ai_name}: {len(context)} chars")
                
                elif choice == "5":
                    await self.demo.run_complete_demo()
                
                elif choice == "6":
                    print("👋 Demo ended. Thanks for exploring BhoolaReelsAI!")
                    break
                
                else:
                    print("Invalid option. Please choose 1-6.")
            
            except Exception as e:
                print(f"Error: {e}")

async def main():
    """Main demo entry point"""
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "interactive":
        demo = InteractiveDemo()
        await demo.run_interactive_demo()
    else:
        demo = BhoolaDemo()
        await demo.run_complete_demo()

if __name__ == "__main__":
    print("🎭 Enhanced BhoolaReelsAI Demo")
    print("Run with 'python demo_enhanced_bhoola.py interactive' for interactive mode")
    print("Or just 'python demo_enhanced_bhoola.py' for full demo")
    print()
    
    asyncio.run(main())
