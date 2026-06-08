import uuid
from datetime import datetime

from storage import ensure_file, load_data, save_data
from utils import (
    cprint,
    ctext,
    format_currency,
    format_date,
    safe_input,
    validate_amount,
    validate_date,
)
from auth import update_user_total_expenses, refresh_user

EXPENSE_FILE = "expenses.json"
CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Healthcare",
    "Education",
    "Entertainment",
    "Other",
]
PAYMENT_METHODS = [
    "Cash",
    "UPI",
    "Credit Card",
    "Debit Card",
    "Net Banking",
]


def load_expenses():
    return ensure_file(EXPENSE_FILE, [])


def save_expenses(expenses):
    save_data(EXPENSE_FILE, expenses)


def get_user_expenses(username: str):
    expenses = load_expenses()
    return [expense for expense in expenses if expense.get("username", "").strip().lower() == username.strip().lower()]


def refresh_totals(username: str):
    user_expenses = get_user_expenses(username)
    total = sum(expense.get("amount", 0) for expense in user_expenses)
    update_user_total_expenses(username, total)
    return total


def print_expenses_table(expenses):
    if not expenses:
        cprint("No expenses found.", "warning")
        return
    header = f"{'#':<4} {'Date':<12} {'Category':<15} {'Amount':<12} {'Method':<12} Description"
    cprint(header, "header")
    print(ctext("-" * len(header), "border"))
    for index, expense in enumerate(expenses, 1):
        print(
            ctext(
                f"{index:<4} {expense['date']:<12} {expense['category']:<15} {format_currency(expense['amount']):<12} {expense['payment_method']:<12} {expense['description']}",
                "text",
            )
        )


def choose_category():
    cprint("Select a category:", "text")
    for index, category in enumerate(CATEGORIES, 1):
        print(ctext(f" {index}. {category}", "text"))
    while True:
        choice = safe_input("Enter category number:")
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        cprint("Invalid selection. Please choose a valid category.", "error")


def choose_payment_method():
    cprint("Select payment method:", "text")
    for index, method in enumerate(PAYMENT_METHODS, 1):
        print(ctext(f" {index}. {method}", "text"))
    while True:
        choice = safe_input("Enter payment method number:")
        if choice.isdigit() and 1 <= int(choice) <= len(PAYMENT_METHODS):
            return PAYMENT_METHODS[int(choice) - 1]
        cprint("Invalid selection. Please choose a valid payment method.", "error")


def add_expense(user):
    cprint("\nAdd a new expense", "header")
    while True:
        try:
            amount = validate_amount(safe_input("Amount (e.g. 1250.50):"))
            break
        except ValueError as exc:
            cprint(str(exc), "error")
    category = choose_category()
    description = safe_input("Description:")
    payment_method = choose_payment_method()
    while True:
        date_input = safe_input("Date (YYYY-MM-DD) or leave blank for today:", allow_empty=True)
        if not date_input:
            expense_date = datetime.now().strftime("%Y-%m-%d")
            break
        try:
            expense_date = validate_date(date_input)
            break
        except ValueError as exc:
            cprint(str(exc), "error")

    expense = {
        "id": str(uuid.uuid4()),
        "username": user["username"],
        "amount": round(amount, 2),
        "category": category,
        "description": description,
        "payment_method": payment_method,
        "date": expense_date,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    expenses = load_expenses()
    expenses.append(expense)
    save_expenses(expenses)
    refresh_totals(user["username"])
    cprint("\nExpense added successfully!", "success")
    cprint(f"Category : {category}", "text")
    cprint(f"Amount   : {format_currency(amount)}", "text")
    cprint(f"Date     : {expense_date}\n", "text")


def view_expenses(user):
    cprint("\nYour expense history", "header")
    expenses = sorted(get_user_expenses(user["username"]), key=lambda item: item["date"], reverse=True)
    print_expenses_table(expenses)


def search_expenses(user):
    cprint("\nSearch expenses", "header")
    options = ["Category", "Date", "Amount Range", "Keyword"]
    for index, option in enumerate(options, 1):
        print(ctext(f" {index}. {option}", "text"))
    choice = safe_input("Choose a search option:")
    expenses = get_user_expenses(user["username"])
    filters = []
    if choice == "1":
        category = choose_category()
        results = [item for item in expenses if item["category"] == category]
    elif choice == "2":
        date_query = safe_input("Enter date (YYYY-MM-DD):")
        try:
            date_query = validate_date(date_query)
            results = [item for item in expenses if item["date"] == date_query]
        except ValueError as exc:
            cprint(str(exc), "error")
            return
    elif choice == "3":
        try:
            min_amount = validate_amount(safe_input("Minimum amount:"))
            max_amount = validate_amount(safe_input("Maximum amount:"))
            if min_amount > max_amount:
                min_amount, max_amount = max_amount, min_amount
            results = [item for item in expenses if min_amount <= item["amount"] <= max_amount]
        except ValueError as exc:
            cprint(str(exc), "error")
            return
    elif choice == "4":
        keyword = safe_input("Enter keyword:").lower()
        results = [item for item in expenses if keyword in item["description"].lower() or keyword in item["category"].lower()]
    else:
        cprint("Invalid search option.", "error")
        return
    cprint(f"\nSearch results: {len(results)} record(s)", "success")
    print_expenses_table(results)


def select_expense(expenses):
    if not expenses:
        cprint("No expenses available to select.", "warning")
        return None
    print_expenses_table(expenses)
    while True:
        choice = safe_input("Enter expense number:")
        if choice.isdigit() and 1 <= int(choice) <= len(expenses):
            return expenses[int(choice) - 1]
        cprint("Please enter a valid expense number.", "error")


def edit_expense(user):
    cprint("\nEdit an expense", "header")
    expenses = sorted(get_user_expenses(user["username"]), key=lambda item: item["date"], reverse=True)
    expense = select_expense(expenses)
    if not expense:
        return
    cprint("Leave fields blank to keep current values.", "text")
    print(ctext(f"Current amount: {format_currency(expense['amount'])}", "text"))
    print(ctext(f"Current category: {expense['category']}", "text"))
    print(ctext(f"Current payment method: {expense['payment_method']}", "text"))
    print(ctext(f"Current description: {expense['description']}", "text"))
    try:
        amount_input = safe_input("New amount:", allow_empty=True)
        if amount_input:
            expense["amount"] = round(validate_amount(amount_input), 2)
    except ValueError as exc:
        cprint(str(exc), "error")
        return
    category_choice = safe_input("Change category? (y/n):", allow_empty=True).lower()
    if category_choice == "y":
        expense["category"] = choose_category()
    payment_choice = safe_input("Change payment method? (y/n):", allow_empty=True).lower()
    if payment_choice == "y":
        expense["payment_method"] = choose_payment_method()
    description_input = safe_input("New description:", allow_empty=True)
    if description_input:
        expense["description"] = description_input
    save_expense_changes(expense)
    refresh_totals(user["username"])
    cprint("Expense updated successfully.", "success")


def save_expense_changes(updated_expense):
    expenses = load_expenses()
    for idx, expense in enumerate(expenses):
        if expense.get("id") == updated_expense.get("id"):
            expenses[idx] = updated_expense
            break
    save_expenses(expenses)


def delete_expense(user):
    cprint("\nDelete an expense", "header")
    expenses = sorted(get_user_expenses(user["username"]), key=lambda item: item["date"], reverse=True)
    expense = select_expense(expenses)
    if not expense:
        return
    print(ctext(f"Expense to delete: {expense['description']} - {format_currency(expense['amount'])}", "warning"))
    confirm = safe_input("Type DELETE to confirm:")
    if confirm != "DELETE":
        cprint("Deletion cancelled.", "warning")
        return
    all_expenses = load_expenses()
    all_expenses = [item for item in all_expenses if item.get("id") != expense.get("id")]
    save_expenses(all_expenses)
    refresh_totals(user["username"])
    cprint("Expense removed successfully.", "success")
