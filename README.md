# Expense Analyzer CLI

A modular Python CLI application for tracking, validating, storing, and analyzing personal expenses.

## Features

- Expense creation
- Expense validation
- Current date generation
- JSON-ready expense structure
- Unit tests with pytest
- Modular project structure

## Project Structure

```text
expense-analyzer-cli/
|
├── src/
|  ├── expenses.py
|  ├── utils.py
|  └── validators.py
|  
├── tests/
|  ├── test_expenses.py
|  ├── test_utils.py
|  └── test_validators.py
|
├── data/
├── .gitignore
├── LICENSE
├── requirements.txt
└── README.md
```

## Running Tests

```bash
pytest
```

---

## Technologies

- Python 3
- Pytest

## Current Status

### Phase 1 - CLI Foundation

Implemented:

- validators
- expense creation
- utility helpers
- unit tests

Planned:

- JSON persistence
- statistics
- CSV export 
- interactive CLI menu