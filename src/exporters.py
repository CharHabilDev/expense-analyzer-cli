import csv
from pathlib import Path

CSV_FIELDS = ['category', 'amount', 'date']

def ensure_data_file(csv_file_path: str | Path) -> None:
    """Ensure the data directory and csv file exist."""

    path = Path(csv_file_path)

    if not path.parent.exists():
        path.parent.mkdir(parents=True, exist_ok=True)


def export_expenses_to_csv(csv_file_path: str | Path, expenses: list[dict[str, str | float]]) -> None:
    """Export expenses data to a csv file."""

    ensure_data_file(csv_file_path)

    path = Path(csv_file_path)

    try:
        with path.open('w', encoding='utf-8', newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=CSV_FIELDS)

            writer.writeheader()

            for expense in expenses:
                writer.writerow(expense)

    except PermissionError:
        print(f"Permission denied.")

    except OSError as error:
        print(f"System error : {error}.")