# Spendly — Expense Tracker: Full Implementation Plan

## Project Audit — Current State

Your **Spendly** project is a Flask-based personal expense tracker. Here's what exists today vs what's still a placeholder:

### ✅ What's Built

| Component | Status | Notes |
|:---|:---|:---|
| Flask app scaffold | ✅ Done | `app.py` with route stubs |
| Landing page | ✅ Done | Hero section, feature cards, CTA — well designed |
| Login page UI | ✅ Done | Form present, but **no backend logic** (POST handler missing) |
| Register page UI | ✅ Done | Form present, but **no backend logic** (POST handler missing) |
| Terms & Conditions | ✅ Done | Full legal content page |
| Base template & navbar | ✅ Done | Jinja2 layout with DM Serif + DM Sans typography |
| CSS design system | ✅ Done | 586 lines, variables, responsive breakpoints |
| Run Guide docs | ✅ Done | Setup instructions for all OS |

### ❌ What's Placeholder / Missing

| Component | Status | Notes |
|:---|:---|:---|
| **Database (`db.py`)** | ❌ Empty | Only comments — no `get_db()`, `init_db()`, `seed_db()` |
| **User authentication** | ❌ Missing | No session management, password hashing, login/register POST |
| **Logout** | ❌ Stub | Returns plain text "coming in Step 3" |
| **Profile page** | ❌ Stub | Returns plain text "coming in Step 4" |
| **Add expense** | ❌ Stub | Returns plain text "coming in Step 7" |
| **Edit expense** | ❌ Stub | Returns plain text "coming in Step 8" |
| **Delete expense** | ❌ Stub | Returns plain text "coming in Step 9" |
| **Dashboard** | ❌ Missing | No expense listing / summary page at all |
| **Categories** | ❌ Missing | No category management |
| **Charts / Analytics** | ❌ Missing | Landing page *shows* mock bars but no real data |
| **Export (CSV/PDF)** | ❌ Missing | Not mentioned in current routes |
| **Privacy Policy** | ❌ Missing | Footer links to `#` placeholder |
| **JavaScript (`main.js`)** | ❌ Empty | Just a comment |
| **Tests** | ❌ Missing | pytest in requirements but no test files |
| **Flash messages** | ❌ Missing | No success/error notification system |
| **Secret key** | ❌ Missing | `app.secret_key` not set (required for sessions) |

---

## Gap Analysis Summary

```mermaid
pie title "Project Completion"
    "Built & Working" : 25
    "UI Only (No Backend)" : 15
    "Placeholder / Stub" : 25
    "Completely Missing" : 35
```

The project has a **solid frontend foundation** (design system, landing page, auth form layouts) but **zero backend functionality**. The entire data layer, authentication system, and core expense tracking logic needs to be built.

---

## User Review Required

> [!IMPORTANT]
> **Technology Decisions** — The current project uses **Flask + SQLite + Jinja2** (server-rendered). This plan continues with that stack. If you want to switch to a JavaScript SPA (React/Vue) + REST API approach instead, let me know before I start.

> [!IMPORTANT]
> **Payment Method Tracking** — Your earlier conversation mentioned tracking payment methods (Cash, UPI, Credit Card, Debit Card, Net Banking). Should I include this in the expense schema, or keep it simple with just category + amount + date?

> [!WARNING]
> **No User Auth Currently** — The login/register forms submit via POST but there's no POST handler. Do you want full session-based auth with password hashing (recommended), or a simpler demo mode without real passwords?

---

## Open Questions

1. **Monthly budget limits** — Do you want to set budgets per category (e.g., ₹5000/month for Food) with alerts when exceeded?
2. **Multi-user** — Should multiple users be able to register and each see only their own expenses, or is this a single-user app?
3. **Date range** — The landing page mentions "filter by time period." Do you want weekly/monthly/yearly filters, or a custom date-range picker?
4. **Currency** — The app uses ₹ (INR). Should it support other currencies too, or INR only?

---

## Proposed Changes — 10-Phase Roadmap

### Phase 1: Database Setup
> Foundation — everything else depends on this.

#### [MODIFY] [db.py](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/database/db.py)
- Implement `get_db()` — SQLite connection with `row_factory = sqlite3.Row`, foreign keys ON
- Implement `init_db()` — Create tables:

```sql
-- Users table
CREATE TABLE IF NOT EXISTS users (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT NOT NULL,
    email       TEXT NOT NULL UNIQUE,
    password    TEXT NOT NULL,  -- bcrypt hashed
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Categories table (pre-seeded)
CREATE TABLE IF NOT EXISTS categories (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    name  TEXT NOT NULL UNIQUE,
    icon  TEXT DEFAULT '📦',
    color TEXT DEFAULT '#6b6b6b'
);

-- Expenses table
CREATE TABLE IF NOT EXISTS expenses (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id       INTEGER NOT NULL,
    category_id   INTEGER NOT NULL,
    amount        REAL NOT NULL,
    description   TEXT,
    payment_method TEXT DEFAULT 'Cash',
    expense_date  DATE NOT NULL,
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (category_id) REFERENCES categories(id)
);
```

- Implement `seed_db()` — Insert default categories (Food, Bills, Transport, Health, Shopping, Entertainment, Education, Other) + a demo user with sample expenses

#### [MODIFY] [app.py](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/app.py)
- Add `app.secret_key` for session support
- Register `init_db()` with `app.teardown_appcontext` and CLI command `flask init-db`

#### [NEW] [requirements.txt](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/requirements.txt) (modify)
- Add `bcrypt` for password hashing

---

### Phase 2: User Authentication

#### [MODIFY] [app.py](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/app.py)
- Add POST handler for `/register` — validate input, hash password with bcrypt, insert into DB, redirect to login
- Add POST handler for `/login` — verify email/password, create session (`session['user_id']`), redirect to dashboard
- Implement `/logout` — clear session, redirect to landing
- Create `@login_required` decorator to protect routes
- Add flash message support for success/error notifications

#### [MODIFY] [base.html](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/templates/base.html)
- Update navbar to show "Dashboard" + user name + "Logout" when logged in
- Add flash message display area below navbar

#### [MODIFY] [login.html](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/templates/login.html)
- Add support for flash message rendering (success after registration, errors)

#### [MODIFY] [register.html](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/templates/register.html)
- Add client-side validation (min 8 char password, email format)
- Add terms acceptance checkbox

---

### Phase 3: Dashboard (Main Expense View)

#### [NEW] [dashboard.html](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/templates/dashboard.html)
- Monthly summary card (total spent, category breakdown bars — like the landing page mock but with **real data**)
- Expense list table with columns: Date, Category, Description, Payment Method, Amount
- "Add Expense" button (floating action)
- Month selector (previous/next month navigation)
- Quick stats: Total spent this month, Average per day, Top category

#### [MODIFY] [app.py](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/app.py)
- Add `/dashboard` route — query expenses for current user + selected month, compute summaries, render template

#### [MODIFY] [style.css](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/static/css/style.css)
- Dashboard layout styles: summary cards, expense table, month picker, floating action button

---

### Phase 4: Expense CRUD (Add / Edit / Delete)

#### [NEW] [add_expense.html](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/templates/add_expense.html)
- Form with: Amount (₹), Category (dropdown), Date (date picker), Description, Payment Method (Cash/UPI/Credit Card/Debit Card/Net Banking)

#### [NEW] [edit_expense.html](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/templates/edit_expense.html)
- Pre-filled form for editing an existing expense

#### [MODIFY] [app.py](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/app.py)
- `/expenses/add` — GET renders form, POST validates + inserts into DB, redirects to dashboard
- `/expenses/<int:id>/edit` — GET renders pre-filled form, POST updates expense (with ownership check)
- `/expenses/<int:id>/delete` — POST-only, deletes expense (with ownership check), redirects to dashboard

---

### Phase 5: Category Management

#### [NEW] [categories.html](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/templates/categories.html)
- List all categories with icon + color swatch
- Add custom category form
- Delete custom categories (prevent deletion if expenses exist)

#### [MODIFY] [app.py](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/app.py)
- `/categories` — list, add, delete routes

---

### Phase 6: Charts & Analytics

#### [NEW] [analytics.html](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/templates/analytics.html)
- **Pie chart** — Category-wise spending distribution for selected month
- **Bar chart** — Monthly spending comparison (last 6 months)
- **Line chart** — Daily spending trend within a month
- **Payment method breakdown** — Donut chart showing Cash vs UPI vs Card
- Use **Chart.js** (CDN) for all visualizations

#### [MODIFY] [app.py](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/app.py)
- `/analytics` route — aggregate data and return JSON for Chart.js, or pass data to template
- API endpoint `/api/expenses/summary` for dynamic chart updates

---

### Phase 7: Export Functionality

#### [MODIFY] [app.py](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/app.py)
- `/expenses/export/csv` — Download monthly expenses as CSV file
- `/expenses/export/pdf` — Download monthly expense report as PDF (use `reportlab` or `weasyprint`)

#### [MODIFY] [requirements.txt](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/requirements.txt)
- Add PDF generation library

#### [MODIFY] [dashboard.html](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/templates/dashboard.html)
- Add export buttons (CSV + PDF) in dashboard header

---

### Phase 8: Profile Management

#### [NEW] [profile.html](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/templates/profile.html)
- Display user info (name, email, member since)
- Edit name/email form
- Change password form (current + new password)
- Account statistics (total expenses logged, most common category, etc.)

#### [MODIFY] [app.py](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/app.py)
- `/profile` — GET renders profile, POST handles updates

---

### Phase 9: Privacy Policy Page

#### [NEW] [privacy.html](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/templates/privacy.html)
- Full privacy policy content page (matching terms.html style)

#### [MODIFY] [base.html](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/templates/base.html)
- Update footer "Privacy Policy" link from `#` to actual route

#### [MODIFY] [app.py](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/app.py)
- Add `/privacy` route

---

### Phase 10: UI/UX Polish & Testing

#### [MODIFY] [style.css](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/static/css/style.css)
- Add micro-animations (fade-in for page loads, slide-in for cards)
- Toast notification styles for flash messages
- Loading states for form submissions
- Better mobile responsive breakpoints for dashboard and analytics

#### [MODIFY] [main.js](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/static/js/main.js)
- Form validation (client-side)
- Confirm dialog for delete actions
- Toast notification system
- Dynamic month picker interactions
- Chart.js initialization and data binding

#### [NEW] [tests/](file:///d:/Learn_AI_Related/expense-tracker_Learn_claude_code/expense-tracker/tests/)
- `test_auth.py` — Registration, login, logout, protected route access
- `test_expenses.py` — CRUD operations, ownership validation
- `test_database.py` — `init_db()`, `seed_db()`, schema integrity
- `conftest.py` — Test fixtures (test client, temp database)

---

## 🚀 New Feature Proposals (Beyond Current Scope)

These are additional features that would elevate Spendly from a basic tracker to a more complete product:

| Feature | Description | Effort |
|:---|:---|:---|
| **🔄 Recurring Expenses** | Auto-create monthly expenses (rent, subscriptions) | Medium |
| **🌙 Dark Mode** | Toggle dark theme with CSS variables | Low |
| **📱 PWA Support** | Add manifest + service worker for installable web app | Medium |
| **💱 Multi-Currency** | Support USD, EUR, etc. with conversion rates | High |
| **🧾 Receipt Upload** | Attach photos of receipts to expenses | Medium |
| **📊 Budget Alerts** | Set monthly budget limits per category, show warnings | Medium |
| **🔍 Search & Filter** | Full-text search across expenses + multi-filter | Low |
| **📧 Monthly Email Report** | Auto-send monthly spending summary | High |
| **🏷️ Tags** | Add custom tags to expenses for flexible grouping | Low |
| **📅 Calendar View** | Visualize expenses on a calendar heatmap | Medium |

---

## Verification Plan

### Automated Tests
```bash
# Run full test suite
pytest -v

# Run specific test modules
pytest tests/test_auth.py -v
pytest tests/test_expenses.py -v
pytest tests/test_database.py -v
```

### Manual Verification
- [ ] Landing page loads with correct styling at `http://localhost:5001`
- [ ] Register new user → redirects to login with success message
- [ ] Login with registered user → redirects to dashboard
- [ ] Dashboard shows empty state for new user
- [ ] Add expense → appears in dashboard list + updates summary
- [ ] Edit expense → values update correctly
- [ ] Delete expense → removed from list with confirmation
- [ ] Analytics page shows charts with real data
- [ ] Export CSV → valid CSV file downloads
- [ ] Export PDF → formatted report downloads
- [ ] Profile page shows correct user info
- [ ] Change password → old password stops working, new one works
- [ ] Logout → cannot access dashboard without re-login
- [ ] Mobile responsive → all pages usable on 375px width
- [ ] Browser test: Navigate through full user flow in browser

### Database Integrity
```bash
# Initialize database
flask init-db

# Verify tables exist
python -c "import sqlite3; conn = sqlite3.connect('spendly.db'); print(conn.execute('SELECT name FROM sqlite_master WHERE type=\"table\"').fetchall())"
```
