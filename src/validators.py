import math

def validate_amount(amount_str: str) -> float:
    try:
        amount = float(amount_str)

    except ValueError:
        return "Error: amount must be a number."
    
    if math.isnan(amount):
        return "Error: amount cannot be nan."
    
    if math.isinf(amount):
        return "Error: amount cannot be inf or -inf."
    
    if amount <= 0:
        return "Error: amount must be greater than 0."
    
    return amount