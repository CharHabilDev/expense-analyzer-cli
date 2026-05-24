from datetime import datetime

def display_menu() -> None:
    """Affiche le menu"""
    print(""" 
=== Expense Analyzer ===
          
1. Add expense
2. View expenses
3. View statistics
4. Export CSV
5. Exit
          """)
    

def get_current_date() -> str:
    """Return the current date in YYYY-MM-DD format."""
    
    now = datetime.now()

    return now.strftime("%Y-%m-%d")