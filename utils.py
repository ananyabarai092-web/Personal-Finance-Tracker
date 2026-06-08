import os
import re
from datetime import datetime
from colorama import init, Fore, Style

from storage import BASE_DIR

THEMES = {
    "Dark": {
        "border": Fore.CYAN,
        "header": Fore.LIGHTWHITE_EX,
        "text": Fore.WHITE,
        "success": Fore.GREEN,
        "warning": Fore.YELLOW,
        "error": Fore.LIGHTRED_EX,
    },
    "Light": {
        "border": Fore.BLUE,
        "header": Fore.BLACK,
        "text": Fore.BLACK,
        "success": Fore.GREEN,
        "warning": Fore.MAGENTA,
        "error": Fore.RED,
    },
}

theme = THEMES["Dark"]


def init_app():
    init(autoreset=True)
    set_theme("Dark")


def set_theme(theme_name: str):
    global theme
    theme = THEMES.get(theme_name, THEMES["Dark"])


def ctext(message: str, style: str = "text") -> str:
    return f"{theme.get(style, theme['text'])}{message}{Style.RESET_ALL}"


def cprint(message: str, style: str = "text") -> None:
    print(ctext(message, style))


def print_header(title: str) -> None:
    border = "=" * 40
    print(ctext(border, "border"))
    print(ctext(f"{title.center(40)}", "header"))
    print(ctext(border, "border"))


def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def safe_input(prompt: str, allow_empty: bool = False) -> str:
    while True:
        value = input(ctext(prompt, "text") + " ")
        if allow_empty or value.strip():
            return value.strip()
        cprint("Input cannot be empty. Please try again.", "error")


def validate_date(value: str) -> str:
    try:
        parsed = datetime.strptime(value.strip(), "%Y-%m-%d")
        return parsed.strftime("%Y-%m-%d")
    except ValueError:
        raise ValueError("Please enter a valid date in YYYY-MM-DD format.")


def validate_amount(value: str) -> float:
    amount = float(value)
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    return amount


def format_currency(amount: float) -> str:
    return f"₹{amount:,.2f}"


def parse_amount(value: str) -> float:
    cleaned = re.sub(r"[^0-9.]+", "", value)
    return validate_amount(cleaned)


def format_date(value: str) -> str:
    try:
        parsed = datetime.strptime(value, "%Y-%m-%d")
        return parsed.strftime("%Y-%m-%d")
    except ValueError:
        return value


def build_file_path(filename: str) -> str:
    return str(BASE_DIR / filename)
