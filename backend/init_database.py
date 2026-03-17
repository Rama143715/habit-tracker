#!/usr/bin/env python
"""
Initialize the database - creates all tables
Run this ONCE to set up the database
"""

import sys
import os

# Add parent directory to path so we can import app
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app, db

def init_database():
    print("\n" + "="*60)
    print("🗄️  INITIALIZING DATABASE")
    print("="*60)
    
    with app.app_context():
        print("Creating tables...")
        db.create_all()
        print("✅ Tables created successfully!\n")
        
        # Verify tables exist
        import sqlite3
        conn = sqlite3.connect('habit_tracker.db')
        cursor = conn.cursor()
        
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        print("📋 Database Tables:")
        for table in tables:
            cursor.execute(f"SELECT COUNT(*) FROM {table[0]};")
            count = cursor.fetchone()[0]
            print(f"   ✓ {table[0]}: {count} records")
        
        conn.close()
        print("\n" + "="*60)
        print("✅ Database ready to use!")
        print("="*60 + "\n")

if __name__ == "__main__":
    init_database()
