from src.utils import get_current_date


# ====================
# GET CURRENT DATE
# ====================

def test_current_date_type():
    current_date = get_current_date()

    assert isinstance(current_date, str)


def test_current_date_format():
    current_date = get_current_date()
    
    year, month, day = current_date.split("-")

    assert year.isdigit() and len(year) == 4 
    assert month.isdigit() and len(month) == 2 
    assert day.isdigit() and len(day) == 2


def test_current_date_has_three_parts():
    current_date = get_current_date()
    
    current_date_parts = current_date.split("-")

    assert len(current_date_parts) == 3

    assert current_date.count('-') == 2


def test_current_date_len():
    current_date = get_current_date()

    assert len(current_date) == 10 