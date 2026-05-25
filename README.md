# Expense Analyzer CLI

A modular Python CLI application for tracking, validating, storing, and analyzing personal expenses.

## Features

- Expense creation
- Expense validation
- Current date generation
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
│  ├── main.py
│  ├── storage.py
│  ├── utils.py
│  └── validators.py
│  
├── tests/
│  ├── test_expenses.py
│  ├── test_utils.py
│  └── test_validators.py
│
├── data/
│  └── expenses.json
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

## Current Status

### Phase 1 - CLI Foundation

Implemented:

- validators
- expense creation
- utility helpers
- unit tests
- JSON persistence
- expense loading and saving
- interactive CLI workflow
- persistent expense storage

Planned:

- expense display
- statistics
- CSV export 
- advanced input handling