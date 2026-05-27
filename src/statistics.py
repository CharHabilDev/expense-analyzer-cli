def calculate_total_expenses(expenses: list[dict[str, str | float]]) -> float:
    """Calculate the total of all expenses."""

    return sum(expense['amount'] for expense in expenses)