from utils import (
    clear_screen,
    cprint,
    ctext,
    init_app,
    print_header,
    safe_input,
    set_theme,
)
import auth
import analytics
import budget
import expenses
import profile

THEMES = ["Dark", "Light"]


def welcome_screen():
    clear_screen()
    print_header("PERSONAL FINANCE TRACKER")
    cprint("A smart expense management tool for finance workflows.", "text")
    cprint("Manage your expenses with clarity, confidence, and control.", "text")
    print(ctext("=" * 52, "border"))


def print_menu_card(title: str, items: list):
    width = 52
    border = "=" * width
    cprint(border, "border")
    print(ctext(f"{title.center(width)}", "header"))
    cprint(border, "border")
    for index, item in enumerate(items, 1):
        line = f"| {index:2d}. {item.ljust(width - 8)} |"
        print(ctext(line, "text"))
    cprint(border, "border")


def auth_menu():
    while True:
        print_menu_card("MENU", ["Register", "Login", "Exit"])
        choice = safe_input("Enter option number:")
        if choice == "1":
            return auth.register_user()
        if choice == "2":
            return auth.login_user()
        if choice == "3":
            cprint("Goodbye. Your finance data is safe.", "success")
            raise SystemExit
        cprint("Please select a valid option.", "error")


def theme_menu():
    print_menu_card("THEME SELECTOR", THEMES)
    choice = safe_input("Enter theme number:")
    if choice.isdigit() and 1 <= int(choice) <= len(THEMES):
        set_theme(THEMES[int(choice) - 1])
        cprint(f"Theme changed to {THEMES[int(choice) - 1]}.", "success")
    else:
        cprint("Invalid theme selection.", "error")


def main_menu(user):
    while True:
        clear_screen()
        menu_items = [
            "Add Expense",
            "View Expenses",
            "Search Expenses",
            "Edit Expense",
            "Delete Expense",
            "Monthly Summary",
            "Category Analytics",
            "Statistics Dashboard",
            "Budget Manager",
            "User Profile",
            "Switch Theme",
            "Logout",
        ]
        print_menu_card(f"MENU - {user['username'].upper()}", menu_items)
        choice = safe_input("Enter option number:")
        if choice == "1":
            expenses.add_expense(user)
        elif choice == "2":
            expenses.view_expenses(user)
        elif choice == "3":
            expenses.search_expenses(user)
        elif choice == "4":
            expenses.edit_expense(user)
        elif choice == "5":
            expenses.delete_expense(user)
        elif choice == "6":
            analytics.monthly_summary(user["username"])
        elif choice == "7":
            analytics.category_analytics(user["username"])
        elif choice == "8":
            analytics.statistics_dashboard(user["username"])
        elif choice == "9":
            budget.set_monthly_budget(user)
        elif choice == "10":
            profile.display_profile(user)
        elif choice == "11":
            theme_menu()
        elif choice == "12":
            cprint("Logging out...", "warning")
            break
        else:
            cprint("Invalid option. Please select a number from the menu.", "error")
        safe_input("\nPress Enter to continue...", allow_empty=True)
        user = auth.refresh_user(user["username"])


def main():
    init_app()
    welcome_screen()
    while True:
        user = auth_menu()
        main_menu(user)


if __name__ == "__main__":
    main()
