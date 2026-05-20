import sqlite3
from flask import g
from werkzeug.security import generate_password_hash

DATABASE = 'expense_tracker.db'

def get_db():
    """Returns a SQLite connection with row_factory and foreign keys enabled"""
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
    return db

def init_db():
    """Creates all required tables"""
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        # Create users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )
        ''')
        # Create expenses table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                amount REAL NOT NULL,
                description TEXT NOT NULL,
                date TEXT NOT NULL,
                category TEXT,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        conn.commit()

def seed_db():
    """Inserts sample development data"""
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
        # Check if we already have seed data
        cursor.execute("SELECT COUNT(*) FROM users")
        count = cursor.fetchone()[0]
        if count == 0:
            # Insert a sample user
            hashed_password = generate_password_hash('password123')
            cursor.execute('''
                INSERT INTO users (name, email, password)
                VALUES (?, ?, ?)
            ''', ('Demo User', 'demo@example.com', hashed_password))
            user_id = cursor.lastrowid
            # Insert sample expenses
            cursor.execute('''
                INSERT INTO expenses (user_id, amount, description, date, category)
                VALUES (?, ?, ?, ?, ?)
            ''', (user_id, 25.50, 'Lunch at cafe', '2026-05-20', 'Food'))
            cursor.execute('''
                INSERT INTO expenses (user_id, amount, description, date, category)
                VALUES (?, ?, ?, ?, ?)
            ''', (user_id, 15.75, 'Bus fare', '2026-05-20', 'Transport'))
            conn.commit()