# Database Setup Specification

## Overview
This document specifies the implementation of the database module for the Spendly expense tracker application.
The database module will handle SQLite database connections, table creation, and seed data insertion.

## Requirements
1. Implement `database/db.py` with the following functions:
   - `get_db()`: Returns a SQLite connection with `row_factory` set to `sqlite3.Row` and foreign keys enabled.
   - `init_db()`: Creates all required tables using `CREATE TABLE IF NOT EXISTS`.
   - `seed_db()`: Inserts sample development data for testing and demonstration.

2. Database Schema:
   - `users` table:
     - `id`: INTEGER PRIMARY KEY AUTOINCREMENT
     - `name`: TEXT NOT NULL
     - `email`: TEXT NOT NULL UNIQUE
     - `password`: TEXT NOT NULL
   - `expenses` table:
     - `id`: INTEGER PRIMARY KEY AUTOINCREMENT
     - `user_id`: INTEGER NOT NULL (foreign key to users.id)
     - `amount`: REAL NOT NULL
     - `description`: TEXT NOT NULL
     - `date`: TEXT NOT NULL (format: YYYY-MM-DD)
     - `category`: TEXT (optional)

3. The `get_db()` function should use Flask's `g` object to store the database connection per request context.

4. The `init_db()` function should be called once to set up the database schema.

5. The `seed_db()` function should insert a sample user and sample expenses only if the database is empty.

## Implementation Details
- Use `sqlite3` module for database operations.
- Use `werkzeug.security.generate_password_hash` to hash passwords for seed data.
- Ensure foreign key constraints are enabled via `PRAGMA foreign_keys = ON`.

## Dependencies
- Flask
- Werkzeug (for password hashing)

## Testing
- Manual testing by running the application and verifying database file creation.
- Automated tests can be added in the future to verify table structures and seed data.

## Acceptance Criteria
- After running `init_db()` and `seed_db()`, a file `expense_tracker.db` should exist in the project root.
- The database should contain the `users` and `expenses` tables with the specified schema.
- The `seed_db()` function should insert at least one user and a few sample expenses.
- The `get_db()` function should return a connection that allows querying and inserting data.
