# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

**Environment Setup:**
- Create virtual environment: `python -m venv venv`
- Activate virtual environment (Windows/Git Bash): `source venv/Scripts/activate`
- Activate virtual environment (Windows CMD): `venv\Scripts\activate.bat`
- Install dependencies: `pip install -r requirements.txt`

**Running the Application:**
- Start development server: `python app.py`
- Application will be available at http://localhost:5001
- Debug mode is enabled by default
- Guide for new setups: See `RUN_GUIDE.md`

**Testing:**
- Run tests: `pytest`
- Run tests with verbose output: `pytest -v`

## Project Structure

**Core Application:**
- `app.py` - Main Flask application with route definitions
- `database/` - Database module (currently placeholder files)
  - `db.py` - Will contain SQLite database connection and initialization logic
  - `__init__.py` - Makes database a Python package

**Frontend:**
- `templates/` - HTML templates using Jinja2 templating
  - `base.html` - Base template with common structure (includes footer with Terms and Conditions and Privacy Policy links)
  - `landing.html` - Home/Landing page
  - `register.html` - User registration page
  - `login.html` - User login page
  - `terms.html` - Terms and Conditions page
- `static/` - Static assets
  - `css/style.css` - Stylesheets
  - `js/main.js` - Client-side JavaScript

**Architecture Overview:**
This is a traditional Flask MVC-inspired structure:
- **Models**: Will be implemented in `database/db.py` (SQLite schema and data access)
- **Views**: Route handlers in `app.py` that render templates
- **Templates**: HTML files in `templates/` directory
- **Static Assets**: CSS, JavaScript, and images in `static/` directory

The application follows a step-by-step implementation approach where each feature (authentication, expense management, etc.) will be added incrementally through route implementations and template enhancements.

## Key Features to Implement (Placeholder Routes)
Currently implemented routes:
- `/` - Landing page
- `/register` - Registration form
- `/login` - Login form

Placeholder routes awaiting implementation:
- `/logout` - User logout
- `/profile` - User profile page
- `/expenses/add` - Add new expense
- `/expenses/<int:id>/edit` - Edit expense
- `/expenses/<int:id>/delete` - Delete expense

Database initialization functions to implement in `database/db.py`:
- `get_db()` - Returns SQLite connection with proper configuration
- `init_db()` - Creates all required tables
- `seed_db()` - Inserts sample development data