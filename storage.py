import json
from pathlib import Path

BASE_DIR = Path(__file__).parent


def file_path(filename: str) -> Path:
    return BASE_DIR / filename


def ensure_file(filename: str, default_data):
    path = file_path(filename)
    if not path.exists():
        save_data(filename, default_data)
        return default_data
    return load_data(filename, default_data)


def load_data(filename: str, default_data):
    path = file_path(filename)
    try:
        with path.open("r", encoding="utf-8") as file:
            content = file.read().strip()
            if not content:
                return default_data
            data = json.loads(content)
            if data is None:
                return default_data
            return data
    except FileNotFoundError:
        save_data(filename, default_data)
        return default_data
    except json.JSONDecodeError:
        backup = path.with_suffix(path.suffix + ".bak")
        try:
            path.replace(backup)
        except Exception:
            pass
        save_data(filename, default_data)
        return default_data
    except Exception:
        return default_data


def save_data(filename: str, data) -> None:
    path = file_path(filename)
    try:
        with path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
    except Exception as exc:
        print(f"Failed to write {filename}: {exc}")
