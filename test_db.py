import sys
sys.path.insert(0, '.')

from database.db import init_db, seed_db, get_db
import sqlite3
from flask import Flask

# Create a Flask app for context
app = Flask(__name__)

with app.app_context():
    # Initialize the database
    init_db()
    print("Database initialized.")

    # Seed the database
    seed_db()
    print("Database seeded.")

    # Check the contents
    db = get_db()
    cursor = db.execute("SELECT * FROM users")
    users = cursor.fetchall()
    print(f"Users: {len(users)}")
    for user in users:
        print(f"  {user}")

    cursor = db.execute("SELECT * FROM expenses")
    expenses = cursor.fetchall()
    print(f"Expenses: {len(expenses)}")
    for expense in expenses:
        print(f"  {expense}")

# Also check the raw SQLite file to ensure it exists
import os
print(f"Database file exists: {os.path.exists('expense_tracker.db')}")