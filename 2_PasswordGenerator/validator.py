import config

"""
Checks if a finished password string meets all the requirements.
"""


def is_valid_password(password):
    # Rule 1: Must start with a letter (capital or lower-case)
    first_char = password[0]
    if first_char not in config.UPPER_SET and first_char not in config.LOWER_SET:
        return False

    n_upper = 0
    n_lower = 0
    n_digit = 0
    n_symbol = 0

    for char in password:
        if char in config.UPPER_SET:
            n_upper += 1
        elif char in config.LOWER_SET:
            n_lower += 1
        elif char in config.DIGIT_SET:
            n_digit += 1
        elif char in config.SYMBOL_SET:
            n_symbol += 1

    # Rule 2: Max 2 capital letters
    if n_upper > 2:
        return False

    # Rule 3: Max 2 special symbols
    if n_symbol > 2:
        return False

    # Rule 4: At least one from each category
    if n_upper == 0 or n_lower == 0 or n_digit == 0 or n_symbol == 0:
        return False

    return True
