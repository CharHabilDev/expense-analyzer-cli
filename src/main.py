from src.utils import display_menu
from src.expenses import prompt_expense, display_expenses
from src.storage import load_expenses, save_expenses
from src.statistics import display_statistics


def get_user_choice() -> str:
    """Prompt and return the user's menu choice."""

    return input("Enter your choice: ").strip()


def main() -> None:
    """Control the main workflow of the application."""

    filepath = "data/expenses.json"
    expenses = load_expenses(filepath)
   
    while True: 
        display_menu()

        user_choice = get_user_choice()

        if user_choice == "1":
            expense = prompt_expense()

            if expense is None:
                print("Invalid data.")
            
            else:
                expenses.append(expense)

        elif user_choice == "2":
            display_expenses(expenses)

        elif user_choice == "3":
            display_statistics(expenses)

        elif user_choice == "5":
            save_expenses(filepath, expenses)
            print("Expense added successfully.")
            print("See you soon.")
            break

        else:
            print("Invalid option.")


if __name__ == '__main__':
    main()