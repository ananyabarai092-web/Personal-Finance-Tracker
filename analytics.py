from collections import Counter, defaultdict
from datetime import datetime, timedelta

from utils import cprint, ctext, format_currency
from expenses import get_user_expenses, CATEGORIES
from budget import get_budget_report


def monthly_summary(username: str):
    cprint("\nMonthly summary", "header")
    expenses = get_user_expenses(username)
    now = datetime.now()
    month_expenses = [item for item in expenses if item["date"][:7] == now.strftime("%Y-%m")]
    total = sum(item["amount"] for item in month_expenses)
    count = len(month_expenses)
    average = total / count if count else 0
    highest = max((item["amount"] for item in month_expenses), default=0)
    lowest = min((item["amount"] for item in month_expenses), default=0)
    budget_data = get_budget_report(username, total)

    cprint(f"Total Expenses   : {format_currency(total)}", "text")
    cprint(f"Transactions     : {count}", "text")
    cprint(f"Average Expense  : {format_currency(average)}", "text")
    cprint(f"Highest Expense  : {format_currency(highest)}", "text")
    cprint(f"Lowest Expense   : {format_currency(lowest)}", "text")
    if budget_data.get("budget") > 0:
        cprint(f"Budget           : {format_currency(budget_data['budget'])}", "text")
        cprint(f"Remaining Budget : {format_currency(budget_data['remaining'])}", "text")
        if budget_data["warning"]:
            cprint("⚠ Budget Limit Reached", "warning")


def category_analytics(username: str):
    cprint("\nCategory analytics", "header")
    expenses = get_user_expenses(username)
    if not expenses:
        cprint("No expenses to analyze.", "warning")
        return
    totals = Counter()
    for item in expenses:
        totals[item["category"]] += item["amount"]
    total_spent = sum(totals.values())
    for category in CATEGORIES:
        value = totals.get(category, 0)
        if value > 0:
            percent = value / total_spent * 100
            cprint(f"{category:<12} {format_currency(value):<14} ({percent:,.1f}%)", "text")


def statistics_dashboard(username: str):
    cprint("\nStatistics dashboard", "header")
    expenses = get_user_expenses(username)
    if not expenses:
        cprint("No expense data available.", "warning")
        return
    total = sum(item["amount"] for item in expenses)
    count = len(expenses)
    average = total / count if count else 0
    highest = max(item["amount"] for item in expenses)
    lowest = min(item["amount"] for item in expenses)
    category_counts = Counter(item["category"] for item in expenses)
    method_counts = Counter(item["payment_method"] for item in expenses)
    most_used_category = category_counts.most_common(1)[0][0] if category_counts else "N/A"
    most_used_method = method_counts.most_common(1)[0][0] if method_counts else "N/A"

    cprint(f"Total Expenses        : {format_currency(total)}", "text")
    cprint(f"Average Expense       : {format_currency(average)}", "text")
    cprint(f"Highest Expense       : {format_currency(highest)}", "text")
    cprint(f"Lowest Expense        : {format_currency(lowest)}", "text")
    cprint(f"Most Used Category    : {most_used_category}", "text")
    cprint(f"Most Used Payment     : {most_used_method}", "text")
    cprint("Monthly Spending Trend:", "text")
    for month_label, amount in spending_trend(username).items():
        cprint(f" {month_label:<10} {format_currency(amount)}", "text")


def spending_trend(username: str):
    now = datetime.now()
    trend = defaultdict(float)
    expenses = get_user_expenses(username)
    for item in expenses:
        try:
            item_month = datetime.strptime(item["date"], "%Y-%m-%d").strftime("%Y-%m")
        except ValueError:
            continue
        trend[item_month] += item["amount"]

    def month_key(base, offset):
        year = base.year
        month = base.month - offset
        while month <= 0:
            month += 12
            year -= 1
        return f"{year:04d}-{month:02d}"

    results = {}
    for offset in range(5, -1, -1):
        key = month_key(now, offset)
        results[key] = round(trend.get(key, 0), 2)
    return results
