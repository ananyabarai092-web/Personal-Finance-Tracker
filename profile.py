from collections import Counter

from auth import refresh_user
from expenses import get_user_expenses
from utils import cprint, format_currency


def display_profile(user):
    cprint("\nUser profile", "header")
    expenses = get_user_expenses(user["username"])
    total_transactions = len(expenses)
    total_spending = sum(item["amount"] for item in expenses)
    category_counts = Counter(item["category"] for item in expenses)
    favorite_category = category_counts.most_common(1)[0][0] if category_counts else "N/A"
    profile_user = refresh_user(user["username"])

    cprint(f"Username             : {profile_user['username']}", "text")
    cprint(f"Account Created      : {profile_user['created_at']}", "text")
    cprint(f"Total Transactions   : {total_transactions}", "text")
    cprint(f"Total Spending       : {format_currency(total_spending)}", "text")
    cprint(f"Favorite Category    : {favorite_category}", "text")
