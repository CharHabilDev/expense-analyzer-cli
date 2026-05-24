import math

def validate_amount(amount_str: str) -> float | None:
    """Validate and convert an expense amount"""

    try:
        amount = float(amount_str)

    except ValueError:
        return None
    
    if math.isnan(amount):
        return None
    
    if math.isinf(amount):
        return None 
    
    if amount <= 0:
        return None
    
    return amount


def validate_category(category: str) -> str | None:
    """Validate and clean an expense category"""

    category = category.strip()

    if category:
        return category.title()
    
    return None