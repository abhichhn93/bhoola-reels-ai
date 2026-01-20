#!/usr/bin/env python3
"""
BhoolaVibes Tracker - Test Script
Quick tests to verify system functionality
"""

import asyncio
import json
import os
import sys
from datetime import datetime

def test_directory_structure():
    """Test if all required directories exist"""
    print("🧪 Testing directory structure...")
    
    required_dirs = [
        "src/",
        "analyzers/", 
        "config/",
        "data/",
        "logs/"
    ]
    
    missing_dirs = []
    for directory in required_dirs:
        if not os.path.exists(directory):
            missing_dirs.append(directory)
    
    if missing_dirs:
        print(f"❌ Missing directories: {missing_dirs}")
        return False
    
    print("✅ All directories present")
    return True

def test_config():
    """Test configuration loading"""
    print("🧪 Testing configuration...")
    
    try:
        from src.config_manager import ConfigManager
        config = ConfigManager()
        
        if not config.get_telegram_token():
            print("⚠️ Telegram bot token not configured")
            return False
        
        print("✅ Configuration loaded successfully")
        return True
        
    except Exception as e:
        print(f"❌ Configuration test failed: {e}")
        return False

def test_analyzers():
    """Test analyzer initialization"""
    print("🧪 Testing analyzers...")
    
    try:
        from src.config_manager import ConfigManager
        from analyzers.analyzer_manager import AnalyzerManager
        
        config = ConfigManager()
        analyzer_manager = AnalyzerManager(config)
        
        status = analyzer_manager.get_analyzer_status()
        print(f"✅ Initialized {len(status)} analyzers:")
        
        for name, info in status.items():
            status_icon = "✅" if info['available'] else "❌"
            print(f"  {status_icon} {name}")
        
        return True
        
    except Exception as e:
        print(f"❌ Analyzer test failed: {e}")
        return False

async def test_data_manager():
    """Test data manager functionality"""
    print("🧪 Testing data manager...")
    
    try:
        from src.data_manager import DataManager
        
        dm = DataManager()
        
        # Test user stats (should handle empty data gracefully)
        stats = await dm.get_user_stats(12345)
        
        if 'total_reels' in stats:
            print("✅ Data manager working")
            return True
        else:
            print("❌ Data manager returned unexpected format")
            return False
        
    except Exception as e:
        print(f"❌ Data manager test failed: {e}")
        return False

async def test_insight_engine():
    """Test insight engine"""
    print("🧪 Testing insight engine...")
    
    try:
        from src.data_manager import DataManager
        from src.insight_engine import InsightEngine
        
        dm = DataManager()
        ie = InsightEngine(dm)
        
        # This should return None for empty data
        insights = await ie.generate_insights(12345)
        
        print("✅ Insight engine working")
        return True
        
    except Exception as e:
        print(f"❌ Insight engine test failed: {e}")
        return False

def test_imports():
    """Test all critical imports"""
    print("🧪 Testing imports...")
    
    try:
        from src.config_manager import ConfigManager
        from src.data_manager import DataManager
        from src.insight_engine import InsightEngine
        from src.telegram_bot import BhoolaVibesBot
        from analyzers.analyzer_manager import AnalyzerManager
        from analyzers.basic_analyzer import BasicAnalyzer
        
        print("✅ All imports successful")
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

async def run_tests():
    """Run all tests"""
    print("🔥 BhoolaVibes Tracker - System Tests")
    print("=" * 50)
    
    tests = [
        ("Directory Structure", test_directory_structure),
        ("Imports", test_imports),
        ("Configuration", test_config),
        ("Analyzers", test_analyzers),
        ("Data Manager", test_data_manager),
        ("Insight Engine", test_insight_engine)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        try:
            if asyncio.iscoroutinefunction(test_func):
                result = await test_func()
            else:
                result = test_func()
            
            if result:
                passed += 1
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {e}")
    
    print("\n" + "=" * 50)
    print(f"📊 Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! System is ready.")
        print("\n📋 Next steps:")
        print("1. Run: python setup.py")
        print("2. Run: python main.py")
        print("3. Start forwarding reels!")
    else:
        print(f"⚠️ {total - passed} tests failed. Check errors above.")
        
    return passed == total

if __name__ == "__main__":
    asyncio.run(run_tests())
