from src.utils import display_menu
from src.expenses import prompt_expense

def get_user_choice() -> str:
    
    return input("Enter your choice: ").strip()


def main() -> None:
    """Prompt and return the user's menu choice."""
   
    while True: 
        display_menu()

        user_choice = get_user_choice()

        if user_choice == "1":
            expense = prompt_expense()

            if expense is None:
                print("Invalid data.")
            
            else:
                ...

        elif user_choice == "5":
            print("See you soon")
            break

        else:
            print("Invalid option.")


if __name__ == '__main__':
    main()