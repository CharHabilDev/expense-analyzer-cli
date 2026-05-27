from src.statistics import (
    calculate_total_expenses, 
    calculate_average_expense, 
    get_highest_expense,
    get_lowest_expense,
    display_statistics)


# =========================
# CALCULATE TOTAL EXPENSES
# =========================

def test_calculate_total_expenses_with_empty_expenses():
    assert calculate_total_expenses([]) == 0.0


def test_calculate_total_expenses_with_one_expense():
    expense = [
        {
            "category": "Food",
            "amount": 15.0,
            "date": "2026-05-27"
        }
    ] 

    assert calculate_total_expenses(expense) == 15.0


def test_calculate_total_expenses_with_more_expenses():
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

    assert calculate_total_expenses(expenses) == 40.0


# ==========================
# CALCULATE AVERAGE EXPENSE
# ==========================

def test_calculate_average_expense_with_empty_expenses():
    assert calculate_average_expense([]) == 0.0


def test_calculate_average_expense_with_one_expense():
    expenses = [
        {
            "category": "Food",
            "amount": 15.0,
            "date": "2026-05-27"
        }
    ]     

    assert calculate_average_expense(expenses) == 15.0


def test_calculate_average_expense_with_more_expenses():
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
        },
        {
            "category": "Shopping",
            "amount": 159.0,
            "date": "2026-05-27"
        }
    ]    

    assert calculate_average_expense(expenses) == 66.33


# =====================
# GET HIGHEST EXPENSE
# ===================== 

def test_get_highest_expense_with_empty_expenses():
    assert get_highest_expense([]) is None


def test_get_highest_expense_with_one_expense():
    expenses = [
        {
            "category": "Food",
            "amount": 15.0,
            "date": "2026-05-27"
        }
    ]   

    expected = {
        "category": "Food",
        "amount": 15.0,
        "date": "2026-05-27"
    }

    assert get_highest_expense(expenses) == expected


def test_get_highest_expense_with_more_expenses():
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
        },
        {
            "category": "Shopping",
            "amount": 159.0,
            "date": "2026-05-27"
        }
    ] 

    expected = {
        "category": "Shopping",
        "amount": 159.0,
        "date": "2026-05-27"
    }

    assert get_highest_expense(expenses) == expected


def test_get_highest_expense_returns_first_match():
    expenses = [
        {
            "category": "Transport",
            "amount": 25.0,
            "date": "2026-05-26"            
        },
        {
            "category": "Party",
            "amount": 159.0,
            "date": "2026-05-27"
        },
        {
            "category": "Food",
            "amount": 15.0,
            "date": "2026-05-27"
        },
        {
            "category": "Shopping",
            "amount": 159.0,
            "date": "2026-05-27"
        }
    ] 

    expected = {
        "category": "Party",
        "amount": 159.0,
        "date": "2026-05-27"
    }


    assert get_highest_expense(expenses) == expected


# ====================
# GET LOWEST EXPENSE
# ====================

def test_get_lowest_expense_with_empty_expenses():
    assert get_lowest_expense([]) is None


def test_get_lowest_expense_with_one_expense():
    expenses = [
        {
            "category": "Food",
            "amount": 15.0,
            "date": "2026-05-27"
        }
    ]   

    expected = {
        "category": "Food",
        "amount": 15.0,
        "date": "2026-05-27"
    }

    assert get_lowest_expense(expenses) == expected


def test_get_lowest_expense_with_more_expenses():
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
        },
        {
            "category": "Shopping",
            "amount": 159.0,
            "date": "2026-05-27"
        }
    ] 

    expected = {
        "category": "Food",
        "amount": 15.0,
        "date": "2026-05-27"
    }

    assert get_lowest_expense(expenses) == expected


def test_get_lowest_expense_returns_first_match():
    expenses = [
        {
            "category": "Transport",
            "amount": 15.0,
            "date": "2026-05-26"            
        },
        {
            "category": "Party",
            "amount": 159.0,
            "date": "2026-05-27"
        },
        {
            "category": "Food",
            "amount": 15.0,
            "date": "2026-05-27"
        },
        {
            "category": "Shopping",
            "amount": 159.0,
            "date": "2026-05-27"
        }
    ] 

    expected = {
        "category": "Transport",
        "amount": 15.0,
        "date": "2026-05-26"
    }

    assert get_lowest_expense(expenses) == expected


# ===================
# DISPLAY STATISTICS
# ===================

def test_display_statistics_with_empty_expenses(capsys):
    display_statistics([])

    captured = capsys.readouterr()

    assert captured.out == "No expense statistics available.\n"
    assert captured.err == ""


def test_display_statistics_valid_expenses(capsys):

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

    expected = """=== Expense Statistics ===\n
Total expenses: $40.00\nAverage expense: $20.00\n
Highest expense:\nTransport - $25.0 - 2026-05-26\n
Lowest expense:\nFood - $15.0 - 2026-05-27\n
Total entries: 2\n"""

    display_statistics(expenses)

    captured = capsys.readouterr()

    assert captured.out == expected
    assert captured.err == ""