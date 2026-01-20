#!/usr/bin/env python3
"""
JSON to PDF Converter for Bhoola's Chat History
Converts daily JSON conversation files to individual and combined PDFs

Author: AI Assistant
Date: July 15, 2025
"""

import json
import os
from pathlib import Path
from datetime import datetime, timedelta
import html

try:
    from weasyprint import HTML, CSS
    WEASYPRINT_AVAILABLE = True
except ImportError:
    WEASYPRINT_AVAILABLE = False

def create_html_from_conversations(conversations, date_str, title="Chat Conversations"):
    """
    Convert conversation JSON data to formatted HTML
    
    Args:
        conversations (list): List of conversation dictionaries
        date_str (str): Date string for the title
        title (str): HTML page title
    
    Returns:
        str: Formatted HTML content
    """
    
    # HTML template with styling
    html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - {date_str}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            margin: 40px;
            color: #333;
            background-color: #fff;
        }}
        
        .header {{
            text-align: center;
            margin-bottom: 40px;
            padding-bottom: 20px;
            border-bottom: 3px solid #4CAF50;
        }}
        
        .header h1 {{
            color: #2c3e50;
            margin: 0;
            font-size: 2.5em;
        }}
        
        .header .date {{
            color: #7f8c8d;
            font-size: 1.2em;
            margin-top: 10px;
        }}
        
        .conversation {{
            margin-bottom: 30px;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }}
        
        .user-message {{
            background-color: #e3f2fd;
            border-left: 5px solid #2196F3;
        }}
        
        .assistant-message {{
            background-color: #f1f8e9;
            border-left: 5px solid #4CAF50;
        }}
        
        .message-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
            padding-bottom: 10px;
            border-bottom: 1px solid #ddd;
        }}
        
        .author {{
            font-weight: bold;
            font-size: 1.1em;
        }}
        
        .user-author {{
            color: #1976D2;
        }}
        
        .assistant-author {{
            color: #388E3C;
        }}
        
        .timestamp {{
            color: #666;
            font-size: 0.9em;
            font-family: 'Courier New', monospace;
        }}
        
        .message-content {{
            white-space: pre-wrap;
            word-wrap: break-word;
            font-size: 1em;
            line-height: 1.7;
        }}
        
        .page-break {{
            page-break-before: always;
        }}
        
        .stats {{
            background-color: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            margin: 30px 0;
            text-align: center;
        }}
        
        .stats h3 {{
            color: #2c3e50;
            margin: 0 0 15px 0;
        }}
        
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
            margin-top: 15px;
        }}
        
        .stat-item {{
            background: white;
            padding: 15px;
            border-radius: 8px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
        }}
        
        .stat-number {{
            font-size: 1.8em;
            font-weight: bold;
            color: #4CAF50;
        }}
        
        .stat-label {{
            color: #666;
            font-size: 0.9em;
            margin-top: 5px;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>Bhoola's AI Chat History</h1>
        <div class="date">{date_str}</div>
    </div>
"""
    
    # Add statistics
    user_messages = len([c for c in conversations if c.get('author') == 'user'])
    assistant_messages = len([c for c in conversations if c.get('author') == 'assistant'])
    total_messages = len(conversations)
    
    # Calculate time span
    if conversations:
        first_time = conversations[0].get('timestamp', '')
        last_time = conversations[-1].get('timestamp', '')
        
        stats_html = f"""
    <div class="stats">
        <h3>Conversation Statistics</h3>
        <div class="stats-grid">
            <div class="stat-item">
                <div class="stat-number">{total_messages}</div>
                <div class="stat-label">Total Messages</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">{user_messages}</div>
                <div class="stat-label">User Messages</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">{assistant_messages}</div>
                <div class="stat-label">AI Responses</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">{first_time[:10] if first_time else 'N/A'}</div>
                <div class="stat-label">Date</div>
            </div>
        </div>
    </div>
"""
        html_template += stats_html
    
    # Add conversations
    for i, conversation in enumerate(conversations):
        author = conversation.get('author', 'unknown')
        timestamp = conversation.get('timestamp', '')
        text = conversation.get('text', '')
        
        # Format timestamp
        try:
            dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
            formatted_time = dt.strftime('%I:%M:%S %p')
        except:
            formatted_time = timestamp
        
        # Escape HTML in the text content
        escaped_text = html.escape(text)
        
        # Determine message class
        message_class = "user-message" if author == "user" else "assistant-message"
        author_class = "user-author" if author == "user" else "assistant-author"
        
        # Add page break every 10 messages to prevent overly long pages
        page_break = ' page-break' if i > 0 and i % 10 == 0 else ''
        
        conversation_html = f"""
    <div class="conversation {message_class}{page_break}">
        <div class="message-header">
            <span class="author {author_class}">{author.title()}</span>
            <span class="timestamp">{formatted_time}</span>
        </div>
        <div class="message-content">{escaped_text}</div>
    </div>
"""
        html_template += conversation_html
    
    html_template += """
</body>
</html>"""
    
    return html_template

def convert_json_to_pdf(json_file_path, output_dir):
    """
    Convert a single JSON file to PDF
    
    Args:
        json_file_path (str): Path to JSON file
        output_dir (str): Output directory for PDF
    
    Returns:
        str: Path to generated PDF file
    """
    json_path = Path(json_file_path)
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    # Load JSON data
    with open(json_path, 'r', encoding='utf-8') as f:
        conversations = json.load(f)
    
    # Extract date from filename
    date_str = json_path.stem.replace('_', '-')
    
    # Create HTML content
    html_content = create_html_from_conversations(conversations, date_str, f"Bhoola Chat - {date_str}")
    
    # Generate PDF
    pdf_filename = f"{json_path.stem}_chat.pdf"
    pdf_path = output_path / pdf_filename
    
    if WEASYPRINT_AVAILABLE:
        html_doc = HTML(string=html_content)
        html_doc.write_pdf(str(pdf_path))
        print(f"✅ Created PDF: {pdf_filename} ({len(conversations)} messages)")
        return str(pdf_path)
    else:
        # Save HTML file as fallback
        html_filename = f"{json_path.stem}_chat.html"
        html_path = output_path / html_filename
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"⚠️  WeasyPrint not available. Created HTML: {html_filename}")
        return str(html_path)

def create_combined_pdf(json_files, output_dir, filename="combined_conversations.pdf"):
    """
    Create a single PDF combining all JSON files
    
    Args:
        json_files (list): List of JSON file paths
        output_dir (str): Output directory
        filename (str): Output filename
    
    Returns:
        str: Path to combined PDF
    """
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    all_conversations = []
    date_range = ""
    
    # Load and combine all conversations
    for json_file in sorted(json_files):
        json_path = Path(json_file)
        with open(json_path, 'r', encoding='utf-8') as f:
            conversations = json.load(f)
        
        # Add date separator
        date_str = json_path.stem.replace('_', '-')
        if not date_range:
            date_range = date_str
        else:
            date_range = f"{date_range.split(' to ')[0]} to {date_str}"
        
        # Add conversations with date context
        for conv in conversations:
            conv['date'] = date_str
            all_conversations.append(conv)
    
    # Create combined HTML
    html_content = create_html_from_conversations(
        all_conversations, 
        date_range, 
        f"Bhoola Complete Chat History ({date_range})"
    )
    
    # Generate combined PDF
    pdf_path = output_path / filename
    
    if WEASYPRINT_AVAILABLE:
        html_doc = HTML(string=html_content)
        html_doc.write_pdf(str(pdf_path))
        print(f"✅ Created combined PDF: {filename} ({len(all_conversations)} total messages)")
        return str(pdf_path)
    else:
        # Save HTML file as fallback
        html_filename = filename.replace('.pdf', '.html')
        html_path = output_path / html_filename
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"⚠️  WeasyPrint not available. Created combined HTML: {html_filename}")
        return str(html_path)

def main():
    """Main function to process June 30 - July 13 conversations"""
    
    print("🚀 Starting JSON to PDF conversion for Bhoola's chat history...")
    print("📅 Date Range: June 30 - July 13, 2025")
    
    # Define paths
    input_dir = Path("outputs/merged_by_date")
    output_dir = Path("outputs/chat_pdfs")
    
    # Check if WeasyPrint is available
    if not WEASYPRINT_AVAILABLE:
        print("⚠️  WeasyPrint not installed. Will generate HTML files instead.")
        print("💡 To install: pip install weasyprint")
    
    # Find JSON files for the date range
    json_files = []
    dates = [
        "2025_06_30", "2025_07_01", "2025_07_02", "2025_07_03", "2025_07_04",
        "2025_07_05", "2025_07_06", "2025_07_07", "2025_07_08", "2025_07_09",
        "2025_07_10", "2025_07_11", "2025_07_12", "2025_07_13"
    ]
    
    for date in dates:
        json_file = input_dir / f"{date}.json"
        if json_file.exists():
            json_files.append(str(json_file))
            print(f"📄 Found: {json_file.name}")
    
    if not json_files:
        print("❌ No JSON files found for the specified date range!")
        return
    
    print(f"\n📊 Processing {len(json_files)} files...")
    
    # Create individual PDFs for each day
    individual_pdfs = []
    for json_file in json_files:
        pdf_path = convert_json_to_pdf(json_file, output_dir)
        individual_pdfs.append(pdf_path)
    
    # Create combined PDF
    print(f"\n📑 Creating combined PDF...")
    combined_pdf = create_combined_pdf(json_files, output_dir, "Bhoola_Complete_Chat_June30_July13.pdf")
    
    # Summary
    print(f"\n🎉 Conversion Complete!")
    print(f"📁 Output directory: {output_dir}")
    print(f"📄 Individual files: {len(individual_pdfs)}")
    print(f"📚 Combined file: {Path(combined_pdf).name}")
    print(f"\n💡 These PDFs are ready to share with other AIs for analysis!")

if __name__ == "__main__":
    main()
