"""
Persistent AI Memory System - Core Database Setup
Based on ChatGPT's analyzed plan for universal AI memory persistence
"""

import sqlite3
import os
from datetime import datetime
from typing import Optional

def create_memory_database(db_path: str = "memory_db.sqlite") -> None:
    """Create the core memory database with all necessary tables"""
    
    # Remove existing database if it exists
    if os.path.exists(db_path):
        os.remove(db_path)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # User preferences and behavioral patterns
    cursor.execute("""
    CREATE TABLE preferences (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT NOT NULL,
        preference_key TEXT NOT NULL,
        preference_value TEXT NOT NULL,
        description TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        UNIQUE(category, preference_key)
    )
    """)
    
    # Documented mistakes and corrections
    cursor.execute("""
    CREATE TABLE mistakes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        mistake_type TEXT NOT NULL,
        description TEXT NOT NULL,
        correction TEXT NOT NULL,
        context TEXT,
        frequency INTEGER DEFAULT 1,
        last_occurred TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    # Creative patterns (humor, style, etc.)
    cursor.execute("""
    CREATE TABLE creative_patterns (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        pattern_type TEXT NOT NULL,
        pattern_name TEXT NOT NULL,
        pattern_data TEXT NOT NULL,
        examples TEXT,
        effectiveness_score INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    # Project-specific context
    cursor.execute("""
    CREATE TABLE projects (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        project_name TEXT NOT NULL UNIQUE,
        description TEXT,
        current_status TEXT,
        key_files TEXT,
        important_context TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    # Episodic memory for conversations
    cursor.execute("""
    CREATE TABLE episodic_notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_date DATE NOT NULL,
        ai_platform TEXT NOT NULL,
        conversation_summary TEXT,
        key_decisions TEXT,
        learned_patterns TEXT,
        mistakes_made TEXT,
        success_moments TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    # Memory linking (A-MEM style)
    cursor.execute("""
    CREATE TABLE memory_links (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        source_table TEXT NOT NULL,
        source_id INTEGER NOT NULL,
        target_table TEXT NOT NULL,
        target_id INTEGER NOT NULL,
        link_type TEXT NOT NULL,
        strength REAL DEFAULT 1.0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    # Insert initial data based on current knowledge
    insert_initial_data(cursor)
    
    conn.commit()
    conn.close()
    
    print(f"✅ Memory database created at {db_path}")

def insert_initial_data(cursor):
    """Insert known preferences and patterns from existing memory files"""
    
    # Communication preferences
    preferences = [
        ("communication", "style", "natural_conversation", "Prefer natural flow like ChatGPT, not technical/structured"),
        ("communication", "interruption", "avoid", "Let user explain fully before responding, don't interrupt"),
        ("communication", "assumptions", "never_make", "Don't assume what user wants based on open files"),
        ("communication", "search_behavior", "github_copilot_only", "When user asks 'what we discussed', only search GitHub Copilot conversation logs"),
        ("memory", "loading", "continuous", "Maintain memory awareness throughout conversation, not just at start"),
        ("humor", "style", "wild_sharp_unexpected", "User prefers wild, sharp, unexpected humor - not surface level"),
        ("project", "primary", "BhoolaReelsAI", "Instagram Reel analysis with emotional learning"),
    ]
    
    for pref in preferences:
        cursor.execute("""
        INSERT INTO preferences (category, preference_key, preference_value, description)
        VALUES (?, ?, ?, ?)
        """, pref)
    
    # Known recurring mistakes
    mistakes = [
        ("assumption", "Making assumptions based on open files", "Wait for user to specify what they want to work on", "audio_analyzer.py example"),
        ("search_wrong_source", "Searching all files when user asks 'what we discussed'", "Only search GitHub Copilot conversation logs", "July 16 2025 example"),
        ("memory_forget", "Forgetting behavioral patterns mid-conversation", "Reference memory throughout conversation", "Daily occurrence"),
        ("technical_revert", "Reverting to technical communication mid-conversation", "Maintain natural conversation style", "User preference violation")
    ]
    
    for mistake in mistakes:
        cursor.execute("""
        INSERT INTO mistakes (mistake_type, description, correction, context)
        VALUES (?, ?, ?, ?)
        """, mistake)
    
    # Current project
    cursor.execute("""
    INSERT INTO projects (project_name, description, current_status, key_files, important_context)
    VALUES (?, ?, ?, ?, ?)
    """, (
        "BhoolaReelsAI",
        "Instagram Reel analysis system with emotional learning and Telegram integration",
        "Phase 2 - Building analyzer modules",
        "BhoolaVibes_Tracker/analyzers/, MASTER_AI_MEMORY.md",
        "User wants automatic Instagram monitoring, not manual forwarding. Audio analyzer currently placeholder."
    ))

if __name__ == "__main__":
    create_memory_database()
