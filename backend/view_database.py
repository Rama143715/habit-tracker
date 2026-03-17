#!/usr/bin/env python
"""
View all database contents
Shows all users, habits, logs, and streaks
"""

import sqlite3
from datetime import datetime

def view_all_data():
    try:
        conn = sqlite3.connect('habit_tracker.db')
        cursor = conn.cursor()
    except Exception as e:
        print(f"❌ Error connecting to database: {e}")
        print("Make sure you ran: python init_database.py")
        return
    
    print("\n" + "="*80)
    print("📊 HABIT TRACKER - ALL DATABASE CONTENTS")
    print("="*80)
    
    # ==================== USERS ====================
    print("\n👤 USERS")
    print("-"*80)
    try:
        cursor.execute("SELECT * FROM users;")
        users = cursor.fetchall()
        
        if users:
            print(f"{'ID':<5} {'Email':<30} {'Username':<20}")
            print("-"*80)
            for user in users:
                print(f"{user[0]:<5} {user[1]:<30} {user[2]:<20}")
        else:
            print("(No users yet)")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # ==================== HABITS ====================
    print("\n\n📝 HABITS")
    print("-"*80)
    try:
        cursor.execute("SELECT id, user_id, name, type, color, category FROM habits;")
        habits = cursor.fetchall()
        
        if habits:
            print(f"{'ID':<5} {'User':<6} {'Name':<25} {'Type':<10} {'Category':<15}")
            print("-"*80)
            for habit in habits:
                print(f"{habit[0]:<5} {habit[1]:<6} {habit[2]:<25} {habit[3]:<10} {habit[5]:<15}")
        else:
            print("(No habits yet)")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # ==================== HABIT LOGS ====================
    print("\n\n📋 HABIT LOGS")
    print("-"*80)
    try:
        cursor.execute("SELECT id, habit_id, date, completed FROM habit_logs ORDER BY date DESC LIMIT 20;")
        logs = cursor.fetchall()
        
        if logs:
            print(f"{'Log ID':<8} {'Habit ID':<10} {'Date':<12} {'Status':<12}")
            print("-"*80)
            for log in logs:
                status = "✓ Completed" if log[3] else "✗ Missed"
                print(f"{log[0]:<8} {log[1]:<10} {log[2]:<12} {status:<12}")
        else:
            print("(No logs yet)")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # ==================== STREAK DATA ====================
    print("\n\n🔥 STREAKS")
    print("-"*80)
    try:
        cursor.execute("""
            SELECT s.habit_id, h.name, s.current_streak, s.longest_streak 
            FROM streak_data s
            JOIN habits h ON s.habit_id = h.id
            ORDER BY s.longest_streak DESC;
        """)
        streaks = cursor.fetchall()
        
        if streaks:
            print(f"{'Habit ID':<10} {'Habit Name':<25} {'Current':<10} {'Longest':<10}")
            print("-"*80)
            for streak in streaks:
                print(f"{streak[0]:<10} {streak[1]:<25} {streak[2]:<10} {streak[3]:<10}")
        else:
            print("(No streaks yet)")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # ==================== SUMMARY ====================
    print("\n\n" + "="*80)
    print("📊 SUMMARY STATISTICS")
    print("="*80)
    
    try:
        cursor.execute("SELECT COUNT(*) FROM users;")
        user_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM habits;")
        habit_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM habit_logs;")
        log_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM habit_logs WHERE completed = 1;")
        completed_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM streak_data;")
        streak_count = cursor.fetchone()[0]
        
        print(f"\nTotal Users:       {user_count}")
        print(f"Total Habits:      {habit_count}")
        print(f"Total Logs:        {log_count}")
        print(f"Completed Logs:    {completed_count}")
        print(f"Missed Logs:       {log_count - completed_count}")
        print(f"Streak Records:    {streak_count}")
        
        if log_count > 0:
            completion_rate = (completed_count / log_count) * 100
            print(f"\n📈 Overall Completion Rate: {completion_rate:.1f}%")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "="*80 + "\n")
    
    conn.close()

if __name__ == "__main__":
    view_all_data()
