# Personal Finance & Expense Tracker

A professional Python personal finance application designed for portfolio-ready showcase. It supports user registration, login, expense CRUD, monthly summaries, analytics, budgeting, theme switching, and data persistence using JSON files.

## Key Features

- User registration and login
- Expense add, view, search, edit, delete
- Monthly summary and category analytics
- Statistics dashboard and budgeting alerts
- JSON persistence with graceful error handling
- Light and dark terminal themes using Colorama
- Modular architecture for resume-friendly code structure

## Files

- `main.py` – Entry point and program flow
- `auth.py` – User authentication and profile tracking
- `expenses.py` – Expense CRUD and management logic
- `analytics.py` – Financial analysis and reports
- `budget.py` – Monthly budgeting and warnings
- `profile.py` – User profile insights
- `storage.py` – JSON file persistence and safe loading
- `utils.py` – UI printing, validation, and theme styling
- `users.json`, `expenses.json`, `budgets.json` – Persistent storage

## Run the App

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the tracker:

```bash
python main.py
```
