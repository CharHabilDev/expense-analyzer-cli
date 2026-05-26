import json
from src.storage import ensure_data_file, load_expenses, save_expenses


# ===================
# ENSURE DATA FILE
# ===================

def test_ensure_data_file_initializes_json_storage(tmp_path):

    filepath = tmp_path / "data" / "expenses.json"

    ensure_data_file(str(filepath))

    assert filepath.parent.exists()
    assert filepath.exists()

    file_content = json.loads(filepath.read_text(encoding="utf-8"))
    assert file_content == []


def test_ensure_data_file_folder_exists_but_not_file(tmp_path):

    folder_path = tmp_path / "data"
    folder_path.mkdir()

    filepath = folder_path / "expenses.json"
    
    ensure_data_file(str(filepath))

    assert filepath.exists()

    file_content = json.loads(filepath.read_text(encoding="utf-8"))
    assert file_content == []


def test_ensure_data_file_does_not_overwrite_existing_file(tmp_path):

    filepath = tmp_path / "data" / "expenses.json"
    filepath.parent.mkdir()

    existing_data = {
        "category": "Transport",
        "amount": 25.0,
        "date": "2026-05-26"
    }

    filepath.write_text(json.dumps(existing_data), encoding="utf-8")

    ensure_data_file(str(filepath))

    file_content = json.loads(filepath.read_text(encoding='utf-8'))

    assert file_content == existing_data