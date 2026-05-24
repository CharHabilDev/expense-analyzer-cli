from src.expenses import create_expense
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