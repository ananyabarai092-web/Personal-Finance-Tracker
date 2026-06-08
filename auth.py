from datetime import datetime

from storage import ensure_file, load_data, save_data
from utils import cprint, ctext, format_date, safe_input

USER_FILE = "users.json"


def load_users():
    return ensure_file(USER_FILE, [])


def save_users(users):
    save_data(USER_FILE, users)


def find_user(username: str):
    users = load_users()
    normalized = username.strip().lower()
    for user in users:
        if user.get("username", "").strip().lower() == normalized:
            return user
    return None


def register_user():
    cprint("\nCreate a new profile", "header")
    while True:
        username = safe_input("Enter a username:")
        if not username:
            cprint("Username cannot be empty.", "error")
            continue
        if find_user(username) is not None:
            cprint("This username is already taken. Choose another.", "error")
            continue
        break

    user = {
        "username": username.strip(),
        "created_at": datetime.now().strftime("%Y-%m-%d"),
        "total_expenses": 0.0,
    }
    users = load_users()
    users.append(user)
    save_users(users)
    cprint(f"Account created successfully for {username}!", "success")
    return user


def login_user():
    cprint("\nLogin to your finance tracker", "header")
    while True:
        username = safe_input("Enter your username:")
        user = find_user(username)
        if user:
            cprint(f"Welcome back, {user['username']}!", "success")
            return user
        cprint("User not found. Please register or try again.", "error")


def refresh_user(username: str):
    return find_user(username)


def update_user_total_expenses(username: str, total: float) -> None:
    users = load_users()
    for user in users:
        if user.get("username", "").strip().lower() == username.strip().lower():
            user["total_expenses"] = round(total, 2)
            break
    save_users(users)
