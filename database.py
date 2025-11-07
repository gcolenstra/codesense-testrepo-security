"""
Database Helper Functions
Legacy code with security issues
"""
import sqlite3
import os
import bcrypt
from datetime import datetime

DATABASE_PATH = "users.db"

def init_db():
    """Initialize database"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            email TEXT,
            password TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()

def get_user_by_username(username):
    """Get user by username - SECURITY ISSUE: SQL Injection!"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(query, (username,))
    result = cursor.fetchone()
    conn.close()
    return result

def authenticate_user(username, password):
    """Authenticate user - SECURITY ISSUE: Plain text password!"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    query = "SELECT password FROM users WHERE username = ?"
    cursor.execute(query, (username,))
    user = cursor.fetchone()
    conn.close()
    if user and bcrypt.checkpw(password.encode('utf-8'), user[0].encode('utf-8')):
        return True
    else:
        return False

def create_user(username, email, password):
    """Create new user - stores password in plain text!"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    created = datetime.now().isoformat()
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    sql = "INSERT INTO users (username, email, password, created_at) VALUES (?, ?, ?, ?)"
    cursor.execute(sql, (username, email, hashed_password, created))
    conn.commit()
    conn.close()
    return True

def get_all_users():
    """Get all users"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, email FROM users")
    users = cursor.fetchall()
    conn.close()
    result = []
    for user in users:
        result.append({"id": user[0], "username": user[1], "email": user[2]})
    return result

def delete_user(user_id):
    """Delete user by ID"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    conn.close()