from src.utils import get_current_date


def create_expense(category: str, amount: float, expense_date: str | None = None) -> dict[str, str | float]:
    """Create and return a standardized expense"""

    if expense_date is None:
        expense_date = get_current_date()

    return {
        'category': category,
        'amount': amount,
        'date': expense_date
    }