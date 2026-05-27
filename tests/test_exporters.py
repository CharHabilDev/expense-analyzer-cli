import csv
from src.exporters import ensure_data_file, export_expenses_to_csv, CSV_FIELDS


# ==================
# ENSURE DATA FILE
# ==================

def test_ensure_data_file_folder_does_not_exists(tmp_path):
    
    filepath = tmp_path / "exports" / "export.csv"

    ensure_data_file(filepath)

    assert filepath.parent.exists()
    assert not filepath.exists()


# =======================
# EXPORT EXPENSES TO CSV   
# =======================

def test_export_expenses_to_csv_with_empty_expenses(tmp_path):
    filepath = tmp_path / 'exports' / 'export.csv'
    filepath.parent.mkdir()

    export_expenses_to_csv(filepath, [])

    with filepath.open('r', encoding='utf-8') as csv_file:
        reader = csv.reader(csv_file)

        csv_file_header = list(reader)
    
    assert csv_file_header == [CSV_FIELDS]


def test_export_expenses_to_csv_with_valid_expenses(tmp_path):

    filepath = tmp_path / "exports" / "export.csv"
    filepath.parent.mkdir()

    expenses = [
        {
            "category": "Transport",
            "amount": 25.0,
            "date": "2026-05-26"
        },
        {
            "category": "Food",
            "amount": 15.0,
            "date": "2026-05-27"
        }
    ]

    expected = [
        ['category','amount','date'], 
        ['Transport','25.0','2026-05-26'], 
        ['Food','15.0','2026-05-27']
    ]

    export_expenses_to_csv(filepath, expenses)

    with filepath.open("r", encoding='utf-8') as csv_file:
        reader = csv.reader(csv_file)   

        csv_file_content = list(reader)
        

    assert csv_file_content == expected