"""
Memory Middleware - FastAPI server for persistent AI memory
Provides REST endpoints and MCP compatibility for cross-platform AI memory
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import sqlite3
import json
from datetime import datetime, date
import uvicorn

app = FastAPI(title="AI Memory Middleware", version="1.0.0")

DATABASE_PATH = "memory_db.sqlite"

class MemoryPreference(BaseModel):
    category: str
    preference_key: str
    preference_value: str
    description: Optional[str] = None

class MistakeLog(BaseModel):
    mistake_type: str
    description: str
    correction: str
    context: Optional[str] = None

class ConversationNote(BaseModel):
    ai_platform: str
    conversation_summary: str
    key_decisions: Optional[str] = None
    learned_patterns: Optional[str] = None
    mistakes_made: Optional[str] = None
    success_moments: Optional[str] = None

def get_db_connection():
    """Get database connection"""
    return sqlite3.connect(DATABASE_PATH)

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"status": "AI Memory Middleware Running", "version": "1.0.0"}

@app.get("/memory/preferences")
async def get_preferences(category: Optional[str] = None):
    """Get all preferences or by category"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    if category:
        cursor.execute("""
        SELECT category, preference_key, preference_value, description 
        FROM preferences WHERE category = ?
        ORDER BY preference_key
        """, (category,))
    else:
        cursor.execute("""
        SELECT category, preference_key, preference_value, description 
        FROM preferences 
        ORDER BY category, preference_key
        """)
    
    preferences = [
        {
            "category": row[0],
            "preference_key": row[1], 
            "preference_value": row[2],
            "description": row[3]
        }
        for row in cursor.fetchall()
    ]
    
    conn.close()
    return preferences

@app.get("/memory/mistakes")
async def get_mistakes(mistake_type: Optional[str] = None):
    """Get documented mistakes and corrections"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    if mistake_type:
        cursor.execute("""
        SELECT mistake_type, description, correction, context, frequency, last_occurred
        FROM mistakes WHERE mistake_type = ?
        ORDER BY frequency DESC, last_occurred DESC
        """, (mistake_type,))
    else:
        cursor.execute("""
        SELECT mistake_type, description, correction, context, frequency, last_occurred
        FROM mistakes 
        ORDER BY frequency DESC, last_occurred DESC
        """)
    
    mistakes = [
        {
            "mistake_type": row[0],
            "description": row[1],
            "correction": row[2], 
            "context": row[3],
            "frequency": row[4],
            "last_occurred": row[5]
        }
        for row in cursor.fetchall()
    ]
    
    conn.close()
    return mistakes

@app.get("/memory/projects/{project_name}")
async def get_project(project_name: str):
    """Get project-specific context"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
    SELECT project_name, description, current_status, key_files, important_context
    FROM projects WHERE project_name = ?
    """, (project_name,))
    
    row = cursor.fetchone()
    conn.close()
    
    if not row:
        raise HTTPException(status_code=404, detail="Project not found")
    
    return {
        "project_name": row[0],
        "description": row[1],
        "current_status": row[2],
        "key_files": row[3],
        "important_context": row[4]
    }

@app.get("/memory/context/full")
async def get_full_context():
    """Get complete memory context for AI injection"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get all preferences
    cursor.execute("SELECT category, preference_key, preference_value FROM preferences")
    preferences = {f"{row[0]}.{row[1]}": row[2] for row in cursor.fetchall()}
    
    # Get top mistakes
    cursor.execute("""
    SELECT mistake_type, description, correction 
    FROM mistakes 
    ORDER BY frequency DESC, last_occurred DESC 
    LIMIT 10
    """)
    mistakes = [
        {"type": row[0], "description": row[1], "correction": row[2]} 
        for row in cursor.fetchall()
    ]
    
    # Get current project
    cursor.execute("""
    SELECT project_name, current_status, important_context 
    FROM projects 
    ORDER BY updated_at DESC 
    LIMIT 1
    """)
    project = cursor.fetchone()
    
    conn.close()
    
    context = {
        "preferences": preferences,
        "top_mistakes": mistakes,
        "current_project": {
            "name": project[0] if project else "None",
            "status": project[1] if project else "None", 
            "context": project[2] if project else "None"
        },
        "generated_at": datetime.now().isoformat()
    }
    
    return context

@app.post("/memory/log/mistake")
async def log_mistake(mistake: MistakeLog):
    """Log a new mistake or update existing one"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Check if mistake exists
    cursor.execute("""
    SELECT id, frequency FROM mistakes 
    WHERE mistake_type = ? AND description = ?
    """, (mistake.mistake_type, mistake.description))
    
    existing = cursor.fetchone()
    
    if existing:
        # Update frequency and last occurred
        cursor.execute("""
        UPDATE mistakes 
        SET frequency = frequency + 1, last_occurred = CURRENT_TIMESTAMP
        WHERE id = ?
        """, (existing[0],))
    else:
        # Insert new mistake
        cursor.execute("""
        INSERT INTO mistakes (mistake_type, description, correction, context)
        VALUES (?, ?, ?, ?)
        """, (mistake.mistake_type, mistake.description, mistake.correction, mistake.context))
    
    conn.commit()
    conn.close()
    
    return {"status": "Mistake logged successfully"}

@app.post("/memory/log/conversation")
async def log_conversation(note: ConversationNote):
    """Log conversation summary and learnings"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
    INSERT INTO episodic_notes 
    (session_date, ai_platform, conversation_summary, key_decisions, 
     learned_patterns, mistakes_made, success_moments)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        date.today(),
        note.ai_platform,
        note.conversation_summary,
        note.key_decisions,
        note.learned_patterns, 
        note.mistakes_made,
        note.success_moments
    ))
    
    conn.commit()
    conn.close()
    
    return {"status": "Conversation logged successfully"}

@app.get("/memory/behavioral-reminders")
async def get_behavioral_reminders():
    """Get key behavioral reminders for active use during conversation"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get communication preferences
    cursor.execute("""
    SELECT preference_value, description 
    FROM preferences 
    WHERE category = 'communication'
    """)
    comm_prefs = cursor.fetchall()
    
    # Get top 5 mistakes to avoid
    cursor.execute("""
    SELECT correction, context
    FROM mistakes 
    ORDER BY frequency DESC
    LIMIT 5
    """)
    avoid_mistakes = cursor.fetchall()
    
    conn.close()
    
    return {
        "communication_rules": [
            {"rule": row[0], "context": row[1]} for row in comm_prefs
        ],
        "avoid_these_mistakes": [
            {"correction": row[0], "context": row[1]} for row in avoid_mistakes  
        ]
    }

# MCP compatibility endpoints
@app.post("/mcp/tools/call")
async def mcp_tool_call(tool_data: Dict[str, Any]):
    """MCP-compatible endpoint for memory access"""
    tool_name = tool_data.get("name")
    
    if tool_name == "get_memory_context":
        return await get_full_context()
    elif tool_name == "log_mistake":
        mistake_data = tool_data.get("arguments", {})
        mistake = MistakeLog(**mistake_data)
        return await log_mistake(mistake)
    else:
        raise HTTPException(status_code=404, detail="Tool not found")

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
