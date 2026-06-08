from datetime import datetime

from storage import ensure_file, load_data, save_data
from utils import cprint, format_currency, safe_input, validate_amount

BUDGET_FILE = "budgets.json"


def load_budgets():
    return ensure_file(BUDGET_FILE, [])


def save_budgets(budgets):
    save_data(BUDGET_FILE, budgets)


def get_budget(username: str) -> float:
    budgets = load_budgets()
    for entry in budgets:
        if entry.get("username", "").strip().lower() == username.strip().lower():
            return entry.get("budget", 0.0)
    return 0.0


def set_monthly_budget(user):
    cprint("\nBudget manager", "header")
    while True:
        try:
            amount = validate_amount(safe_input("Enter monthly budget amount:"))
            break
        except ValueError as exc:
            cprint(str(exc), "error")
    budgets = load_budgets()
    updated = False
    for budget in budgets:
        if budget.get("username", "").strip().lower() == user["username"].strip().lower():
            budget["budget"] = round(amount, 2)
            budget["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            updated = True
            break
    if not updated:
        budgets.append({
            "username": user["username"],
            "budget": round(amount, 2),
            "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })
    save_budgets(budgets)
    cprint(f"Monthly budget set to {format_currency(amount)}", "success")


def get_budget_report(username: str, spent: float) -> dict:
    budget_value = get_budget(username)
    remaining = round(max(0.0, budget_value - spent), 2)
    warning = budget_value > 0 and spent >= budget_value * 0.9
    return {
        "budget": round(budget_value, 2),
        "spent": round(spent, 2),
        "remaining": remaining,
        "warning": warning,
    }
