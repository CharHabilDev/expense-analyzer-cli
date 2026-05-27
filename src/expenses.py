from src.utils import get_current_date
from src.validators import validate_amount, validate_category

def create_expense(category: str, amount: float, expense_date: str | None = None) -> dict[str, str | float]:
    """Create and return a standardized expense"""

    if expense_date is None:
        expense_date = get_current_date()

    return {
        'category': category,
        'amount': amount,
        'date': expense_date
    }


def prompt_expense() -> dict[str, str | float] | None:
    """Prompt the user and return a validated expense."""

    expense_amount_str = input("Enter amount: ").strip()

    expense_amount = validate_amount(expense_amount_str)

    if expense_amount is None:
        return None


    expense_category = input("Enter category: ")

    expense_category = validate_category(expense_category)

    if expense_category is None:
        return None


    return create_expense(expense_category, expense_amount)


def display_expenses(expenses: list[dict[str, str | float]]) -> None:
    if not expenses:
        print("No expenses found.")
        return

    print("=== Expenses ===")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense['category']} - ${expense['amount']:.2f} - {expense['date']}") 