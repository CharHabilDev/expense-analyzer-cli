# Expense Analyzer CLI

A modular Python CLI application for tracking, validating, storing, and analyzing personal expenses.

## Features

- Expense creation
- Expense validation
- Expense display
- Expense statistics
- CSV export
- JSON file persistence
- Expense loading and saving
- Interactive CLI menu
- Error handling for corrupted JSON files
- Unit tests with pytest
- Modular project structure

## Project Structure

```text
expense-analyzer-cli/
│
├── src/
│  ├── expenses.py
│  ├── exporters.py
│  ├── main.py
│  ├── statistics.py
│  ├── storage.py
│  ├── utils.py
│  └── validators.py
│  
├── tests/
│  ├── test_expenses.py
│  ├── test_exporters.py
│  ├── test_statistics.py
│  ├── test_storage.py
│  ├── test_utils.py
│  └── test_validators.py
│
├── data/
│  ├── exports/
│
├── .gitignore
├── LICENSE
├── requirements.txt
└── README.md
```

## Running the Application

```bash
python -m src.main
```

## Running Tests

```bash
pytest
```

---

## Technologies

- Python 3
- Pytest
- pathlib
- JSON
- CSV

## Current Status

### Phase 1 Completed

Implemented:

- Expense validation system
- JSON persistence layer
- CSV export system
- Expense statistics
- Interactive CLI workflow
- Unit and integration tests
- Modular project architecture

## Future Improvements

- delete/update expenses
- category filtering
- SQLite/PostgreSQL integration
- charts/reporting

## Available Statistics

- Total expenses
- Average expense
- Highest expense
- Lowest expense

## Export

Expenses can be exported to CSV format.

## Modules Overview

- `expenses.py` → expense creation and display
- `main.py` → application workflow and menu handling
- `utils.py` → utility helper functions
- `storage.py` → JSON persistence
- `statistics.py` → expense analytics
- `exporters.py` → CSV export
- `validators.py` → input validation

## Author

- Char-Habil