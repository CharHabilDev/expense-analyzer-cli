from src.utils import display_menu


def get_user_choice() -> str:
    
    return input("Enter your choice: ").strip()


def main() -> None:
    """Point d'entrée principal de l'application."""
   
    while True: 
        display_menu()

        user_choice = get_user_choice()

        if user_choice == "5":
            print("See you soon")
            break


if __name__ == '__main__':
    main()