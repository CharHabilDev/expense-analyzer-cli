from pathlib import Path
import json


DEFAULT_DATA = []


def ensure_data_file(filepath: str) -> None:
    """Ensure the data directory and JSON file exist."""

    path = Path(filepath)

    if not path.parent.exists():
        path.parent.mkdir(parents = True, exist_ok = True)
    
    if not path.exists():
        try:
            with path.open("w", encoding="UTF-8") as file:
                json.dump(DEFAULT_DATA, file, indent=4, ensure_ascii=False)

        except PermissionError:
            print(f"Permission denied.")

        except OSError as error:
            print(f"System error : {error}.")


def load_expenses(filepath: str) -> list:
    """Load and return expenses from a JSON file."""

    ensure_data_file(filepath)

    path = Path(filepath)

    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError:
        print("Corrupted or invalid json file.")
        return DEFAULT_DATA.copy()
    
    except PermissionError:
        print(f"Permission denied.")
        return DEFAULT_DATA.copy()

    except OSError as error:
        print(f"System error : {error}.")
        return DEFAULT_DATA.copy()
    

def save_expenses(filepath: str, data: list) -> None:
    """Save expenses data to a JSON file."""
    
    ensure_data_file(filepath)

    path = Path(filepath)

    try:
        with path.open("w", encoding='utf-8') as file:
            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

    except TypeError:
        print("Data not serializable in JSON")
    
    except PermissionError:
        print(f"Permission denied.")

    except OSError as error:
        print(f"System error : {error}.")