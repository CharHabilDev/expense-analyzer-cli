from src.expenses import create_expense, display_expenses
from src.utils import get_current_date


# ================
# CREATE EXPENSE
# ================

def test_create_expense_without_date():
    expected = {
        'category': 'Transport',
        'amount': 5.25,
        'date': get_current_date()
    }

    assert create_expense("Transport", 5.25) == expected


def test_create_expense():
    expected = {
        'category': 'Transport',
        'amount': 5.25,
        'date': "2025-05-23"
    }

    assert create_expense("Transport", 5.25, "2025-05-23") == expected


# =================
# DISPLAY EXPENSES
# =================

def test_display_expenses_with_empty_expenses(capsys):
    display_expenses([])

    captured = capsys.readouterr()

    assert captured.out == "No expenses found.\n"
    assert captured.err == ""


def test_display_expenses_with_valid_expenses(capsys):
    expenses = [
        {
            "category": "Transport",
            "amount": 25.0,
            "date": "2026-05-26"
        }
    ]

    expected = "=== Expenses ===\n1. Transport - $25.00 - 2026-05-26\n"

    display_expenses(expenses)

    captured = capsys.readouterr()

    assert captured.out == expected
    assert captured.err == ""