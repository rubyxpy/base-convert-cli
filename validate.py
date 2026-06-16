'''validate.py

Utility functions for validating numbers and bases used in the base conversion CLI.

The original implementation only accepted uppercase digit characters (A-Z) for bases
greater than 10, which caused validation to fail for common lowercase inputs such as
"ff" for base 16. This patch makes the validation case‑insensitive while preserving
the original behavior for numeric digits.
''' 

import string

# Digits for bases up to 36: 0‑9 + A‑Z
_DIGITS = string.digits + string.ascii_uppercase


def is_valid_base(base: int) -> bool:
    """Return ``True`` if *base* is an integer between 2 and 36 inclusive.

    The function previously allowed ``None`` or non‑integer types to slip
    through, leading to obscure ``TypeError`` later in the conversion pipeline.
    """
    if not isinstance(base, int):
        return False
    return 2 <= base <= 36


def _canonical_digit(char: str) -> str:
    """Return the uppercase representation of *char* if it is a valid digit.

    ``char`` may be a numeric character (0‑9) or an alphabetic digit (A‑Z, a‑z).
    Raises ``ValueError`` if the character is not a valid digit.
    """
    if char.isdigit():
        return char
    # Accept both upper‑ and lower‑case alphabetic digits.
    if char.isalpha():
        upper = char.upper()
        if upper in string.ascii_uppercase:
            return upper
    raise ValueError(f"Invalid digit character: {char!r}")


def is_valid_number(num_str: str, base: int) -> bool:
    """Validate that *num_str* is a correctly formatted number for *base*.

    The function now handles optional leading sign characters ("+" or "-") and
    treats alphabetic digits case‑insensitively. It returns ``True`` only when every
    character (excluding the sign) is a legal digit for the given base.
    """
    if not isinstance(num_str, str) or not isinstance(base, int):
        return False
    if not is_valid_base(base):
        return False

    # Strip optional sign.
    if num_str and num_str[0] in '+-':
        num_body = num_str[1:]
    else:
        num_body = num_str

    if not num_body:
        return False  # No digits after sign.

    max_digit_index = base - 1
    # Build a set of allowed digit characters for the target base.
    allowed = set(_DIGITS[: base])
    try:
        for ch in num_body:
            canonical = _canonical_digit(ch)
            if canonical not in allowed:
                return False
    except ValueError:
        return False
    return True
