#!/usr/bin/env python
import sqlite3
from datetime import datetime

def view_all_data():
    conn = sqlite3.connect('habit_tracker.db')
    cursor = conn.cursor()
    
    print("\n" + "="*80)
    print("📊 COMPLETE HABIT TRACKER DATABASE")
    print("="*80)
    
    # ==================== USERS ====================
    print("\n👤 USERS")
    print("-"*80)
    cursor.execute("SELECT * FROM users;")
    users = cursor.fetchall()
    
    cursor.execute("PRAGMA table_info(users);")
    cols = [col[1] for col in cursor.fetchall()]
    print(f"Columns: {cols}\n")
    
    if users:
        for user in users:
            print(f"ID: {user[0]}, Email: {user[1]}, Username: {user[2]}")
    else:
        print("(No users)")
    
    # ==================== HABITS ====================
    print("\n\n📝 HABITS")
    print("-"*80)
    cursor.execute("SELECT * FROM habits;")
    habits = cursor.fetchall()
    
    cursor.execute("PRAGMA table_info(habits);")
    cols = [col[1] for col in cursor.fetchall()]
    print(f"Columns: {cols}\n")
    
    if habits:
        for habit in habits:
            print(f"ID: {habit[0]}")
            print(f"  User ID: {habit[1]}")
            print(f"  Name: {habit[2]}")
            print(f"  Type: {habit[4]}")
            print(f"  Color: {habit[5]}")
            print(f"  Category: {habit[6]}")
            print()
    else:
        print("(No habits)")
    
    # ==================== HABIT LOGS ====================
    print("\n📋 HABIT LOGS")
    print("-"*80)
    cursor.execute("SELECT * FROM habit_logs;")
    logs = cursor.fetchall()
    
    cursor.execute("PRAGMA table_info(habit_logs);")
    cols = [col[1] for col in cursor.fetchall()]
    print(f"Columns: {cols}\n")
    
    if logs:
        for log in logs:
            completed = "✓" if log[3] else "✗"
            print(f"Log ID: {log[0]} | Habit ID: {log[1]} | Date: {log[2]} | {completed} Completed")
    else:
        print("(No logs)")
    
    # ==================== STREAK DATA ====================
    print("\n\n🔥 STREAK DATA")
    print("-"*80)
    cursor.execute("SELECT * FROM streak_data;")
    streaks = cursor.fetchall()
    
    cursor.execute("PRAGMA table_info(streak_data);")
    cols = [col[1] for col in cursor.fetchall()]
    print(f"Columns: {cols}\n")
    
    if streaks:
        for streak in streaks:
            print(f"Habit ID: {streak[1]} | Current: {streak[2]} | Longest: {streak[3]}")
    else:
        print("(No streaks)")
    
    # ==================== SUMMARY ====================
    print("\n\n" + "="*80)
    print("📊 SUMMARY")
    print("="*80)
    
    cursor.execute("SELECT COUNT(*) FROM users;")
    user_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM habits;")
    habit_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM habit_logs;")
    log_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM streak_data;")
    streak_count = cursor.fetchone()[0]
    
    print(f"Total Users: {user_count}")
    print(f"Total Habits: {habit_count}")
    print(f"Total Logs: {log_count}")
    print(f"Total Streaks: {streak_count}")
    print("\n" + "="*80 + "\n")
    
    conn.close()

if __name__ == "__main__":
    view_all_data()