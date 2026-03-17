#!/usr/bin/env python
"""
Quick database status check
Shows if database exists and is initialized
"""

import sqlite3
import os

def check_database():
    print("\n" + "="*60)
    print("🔍 DATABASE STATUS CHECK")
    print("="*60 + "\n")
    
    # Check if file exists
    db_file = 'habit_tracker.db'
    if not os.path.exists(db_file):
        print(f"❌ Database file not found: {db_file}")
        print("   Run: python init_database.py")
        print("="*60 + "\n")
        return
    
    print(f"✅ Database file exists: {db_file}")
    
    # Check file size
    size = os.path.getsize(db_file)
    print(f"   File size: {size:,} bytes")
    
    # Connect and check tables
    try:
        conn = sqlite3.connect(db_file)
        cursor = conn.cursor()
        
        # Get all tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        if not tables:
            print("\n❌ No tables found in database!")
            print("   Run: python init_database.py")
            conn.close()
            print("="*60 + "\n")
            return
        
        print(f"\n✅ Found {len(tables)} tables:\n")
        
        for table in tables:
            table_name = table[0]
            cursor.execute(f"SELECT COUNT(*) FROM {table_name};")
            count = cursor.fetchone()[0]
            print(f"   ✓ {table_name:<15} : {count:>5} records")
        
        conn.close()
        print("\n✅ Database is ready to use!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
    
    print("="*60 + "\n")

if __name__ == "__main__":
    check_database()
