from src.validators import validate_amount, validate_category


# =========================
# VALIDATE AMOUNT
# =========================

def test_invalid_string_amount():
    assert validate_amount("two") is None


def test_empty_amount():
    assert validate_amount("") is None


def test_nan_amount():
    assert validate_amount("nan") is None


def test_positive_inf_amount():
    assert validate_amount("inf") is None


def test_negative_inf_amount():
    assert validate_amount("-inf") is None


def test_negative_amount():
    assert validate_amount("-8") is None


def test_negative_float_amount():
    assert validate_amount("-5.8") is None


def test_amount_is_zero():
    assert validate_amount("0") is None


def test_valid_integer_amount():
    assert validate_amount("25") == 25.0


def test_valid_integer_amount_with_space():
    assert validate_amount(" 35 ") == 35.0


def test_valid_float_amount():
    assert validate_amount("35.99") == 35.99


def test_small_valid_float_amount():
    assert validate_amount("0.0002") == 0.0002


def test_scientific_notation():
    assert validate_amount("1e2") == 100.0



# ====================
# VALIDATE CATEGORY
# ====================

def test_empty_category():
    assert validate_category("") is None


def test_empty_spacing_category():
    assert validate_category("                                 ") is None


def test_trailing_spaces():
    assert validate_category("transport                ") == "Transport"


def test_surrounding_spaces():
    assert validate_category("   transport   ")  == "Transport"


def test_tab_spacing():
    assert validate_category(" tran\tsport") == "Tran\tSport" # Ce n'est pas la réponse de pytest


def test_case_insensitive_category():
    assert validate_category("TrAnSPORT")  == "Transport"


def test_accented_category():
    assert validate_category("électricité") == "Électricité"


def test_multiple_word_category():
    assert validate_category("video games") == "Video Games"

