import json
from src.storage import ensure_data_file, load_expenses, save_expenses


DEFAULT_DATA = []
# ===================
# ENSURE DATA FILE
# ===================

def test_ensure_data_file_initializes_json_storage(tmp_path):

    filepath = tmp_path / "data" / "expenses.json"

    ensure_data_file(str(filepath))

    assert filepath.parent.exists()
    assert filepath.exists()

    file_content = json.loads(filepath.read_text(encoding="utf-8"))
    assert file_content == DEFAULT_DATA


def test_ensure_data_file_folder_exists_but_not_file(tmp_path):

    folder_path = tmp_path / "data"
    folder_path.mkdir()

    filepath = folder_path / "expenses.json"
    
    ensure_data_file(str(filepath))

    assert filepath.exists()

    file_content = json.loads(filepath.read_text(encoding="utf-8"))
    assert file_content == DEFAULT_DATA


def test_ensure_data_file_does_not_overwrite_existing_file(tmp_path):

    filepath = tmp_path / "data" / "expenses.json"
    filepath.parent.mkdir()

    existing_data = [
        {
            "category": "Transport",
            "amount": 25.0,
            "date": "2026-05-26"
        }
    ]

    filepath.write_text(json.dumps(existing_data), encoding="utf-8")

    ensure_data_file(str(filepath))

    file_content = json.loads(filepath.read_text(encoding='utf-8'))

    assert file_content == existing_data
    assert file_content != DEFAULT_DATA


# ================
# LOAD EXPENSES
# ================

def test_load_expenses_file_does_not_exist(tmp_path):

    filepath = tmp_path / "data" / "expenses.json"
    filepath.parent.mkdir()

    result = load_expenses(str(filepath))

    assert filepath.exists()
    assert result == DEFAULT_DATA


def test_load_expenses_valid_file(tmp_path):

    filepath = tmp_path / "data" / "expenses.json"
    filepath.parent.mkdir()

    existing_data = [
        {
            "category": "Transport",
            "amount": 25.0,
            "date": "2026-05-26"
        }
    ]

    filepath.write_text(json.dumps(existing_data), encoding='utf-8')

    result = load_expenses(str(filepath))

    assert result == existing_data
    assert result != DEFAULT_DATA


def test_load_expenses_corrupted_json(tmp_path):

    filepath = tmp_path / "data" / "expenses.json"
    filepath.parent.mkdir()

    filepath.write_text("{json_invalid:" , encoding="utf-8")

    result = load_expenses(str(filepath))

    assert result == DEFAULT_DATA


# ==============
# SAVE EXPENSES
# ==============

def test_save_expenses_when_file_does_not_exist(tmp_path):

    filepath = tmp_path / "data" / "expenses.json"

    data = [
        {
            "category": "Transport",
            "amount": 25.0,
            "date": "2026-05-27"
        }
    ]

    save_expenses(str(filepath), data)

    file_content = json.loads(filepath.read_text(encoding = 'utf-8'))

    assert file_content == data


def test_save_expenses_overwrites_existing_file(tmp_path):

    filepath = tmp_path / "data" / "expenses.json"
    filepath.parent.mkdir()

    existing_data = [
        {
            "category": "Transport",
            "amount": 25.0,
            "date": "2026-05-26"
        }
    ]

    filepath.write_text(json.dumps(existing_data), encoding='utf-8') 

    new_data = [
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

    save_expenses(str(filepath), new_data)

    file_content = json.loads(filepath.read_text(encoding='utf-8'))

    assert file_content == new_data


def test_save_expenses_not_serializable_data(tmp_path):

    filepath = tmp_path / 'data' / 'data.json'

    data = [
        {
            "category": "Food",
            "amount": 15.0,
            "date": {27, 5, 2026}
        }
    ]

    save_expenses(str(filepath), data)

    assert filepath.exists()

    file_content = filepath.read_text(encoding='utf-8')

    assert file_content != str(data)