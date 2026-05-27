def calculate_total_expenses(expenses: list[dict[str, str | float]]) -> float:
    """Calculate the total of all expenses."""

    return sum(expense['amount'] for expense in expenses)

def calculate_average_expense(expenses: list[dict[str, str | float]]) -> float:

    count = len(expenses)

    if count == 0:
        return 0.0
    
    total = calculate_total_expenses(expenses)
    
    average = total / count

    return round(average, 2)