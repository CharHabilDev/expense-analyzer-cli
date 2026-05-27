def calculate_total_expenses(expenses: list[dict[str, str | float]]) -> float:
    """Calculate the total of all expenses."""

    return sum(expense['amount'] for expense in expenses)


def calculate_average_expense(expenses: list[dict[str, str | float]]) -> float:
    """Calculate the total of all expenses."""

    count = len(expenses)

    if count == 0:
        return 0.0
    
    total = calculate_total_expenses(expenses)
    
    average = total / count

    return round(average, 2)


def get_highest_expense(expenses: list[dict[str, str | float]]) -> dict[str, str | float] | None:
    """Get the highest expense"""

    if not expenses:
        return None
    
    return max(expenses, key=lambda x: x['amount'])


def get_lowest_expense(expenses: list[dict[str, str |  float]]) -> dict[str, str | float] | None:
    """Get the lowest expense."""

    if not expenses:
        return None
    
    return min(expenses, key=lambda x: x['amount'])


def display_statistics(expenses: list[dict[str, str | float]]) -> None:
    """Display the expenses statistics"""

    if not expenses:
        print("No expense statistics available.")
        return

    total = calculate_total_expenses(expenses)
    average = calculate_average_expense(expenses)
    highest = get_highest_expense(expenses)
    lowest = get_lowest_expense(expenses)

    print("=== Expense Statistics ===\n")

    print(f"Total expenses: ${total:.2f}")
    print(f"Average expense: ${average:.2f}\n")

    print("Highest expense:")
    print(f"{highest['category']} - ${highest['amount']} - {highest['date']}")

    print("\nLowest expense:")
    print(f"{lowest['category']} - ${lowest['amount']} - {lowest['date']}")

    print(f"\nTotal entries: {len(expenses)}")    