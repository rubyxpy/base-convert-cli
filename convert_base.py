"""convert_base.py
Utility for converting numbers between arbitrary bases (2‑36).

The original implementation handled only non‑negative numbers and had
limited validation, which caused failures for inputs like "-101" or
bases outside the supported range.  This module now supports optional
leading sign characters, stricter base checks, and provides clear error
messages for invalid digits.
"""

from __future__ import annotations

import string
from typing import Tuple

# Digits used for bases up to 36
_DIGITS = string.digits + string.ascii_uppercase
_DIGIT_MAP = {ch: i for i, ch in enumerate(_DIGITS)}


def _validate_base(base: int) -> None:
    """Validate that *base* is within the supported range (2‑36).

    Raises:
        ValueError: If *base* is not in the range 2‑36.
    """
    if not (2 <= base <= 36):
        raise ValueError(f"Base must be between 2 and 36 inclusive, got {base}.")


def _strip_sign(num: str) -> Tuple[bool, str]:
    """Return a tuple ``(is_negative, stripped_number)``.

    The function recognises an optional leading ``+`` or ``-``.  Whitespace
    surrounding the number is ignored.
    """
    num = num.strip()
    if not num:
        raise ValueError("Empty string cannot be converted.")
    if num[0] in "+-":
        return (num[0] == "-", num[1:])
    return (False, num)


def _int_from_base(num: str, base: int) -> int:
    """Convert a *positive* number string *num* from *base* to an integer.

    This function performs manual validation of each digit, guaranteeing a
    ``ValueError`` with a helpful message when an illegal character is
    encountered.
    """
    value = 0
    for idx, ch in enumerate(num.upper()):
        if ch not in _DIGIT_MAP or _DIGIT_MAP[ch] >= base:
            raise ValueError(
                f"Invalid digit '{ch}' for base {base} at position {idx} in '{num}'."
            )
        value = value * base + _DIGIT_MAP[ch]
    return value


def _to_base(value: int, base: int) -> str:
    """Convert a *non‑negative* integer *value* to its string representation in *base*.
    """
    if value == 0:
        return "0"
    digits: list[str] = []
    while value > 0:
        value, rem = divmod(value, base)
        digits.append(_DIGITS[rem])
    return "".join(reversed(digits))


def convert_base(number: str, from_base: int, to_base: int) -> str:
    """Convert ``number`` from ``from_base`` to ``to_base``.

    The function supports bases from 2 to 36 and accepts an optional leading
    ``+`` or ``-`` sign.  The result preserves the sign of the input.

    Args:
        number: The numeric string to convert. May include a leading ``+`` or
            ``-`` and may contain whitespace which will be ignored.
        from_base: Base of the input number (2‑36).
        to_base: Desired base of the output number (2‑36).

    Returns:
        A string representing ``number`` expressed in ``to_base``.

    Raises:
        ValueError: If the bases are out of range, the input contains invalid
            characters, or the string is empty.
    """
    _validate_base(from_base)
    _validate_base(to_base)

    is_negative, stripped = _strip_sign(number)
    if not stripped:
        raise ValueError("No digits to convert after removing sign.")

    # Convert the stripped positive part to an integer.
    int_value = _int_from_base(stripped, from_base)

    # Convert integer to the target base.
    converted = _to_base(int_value, to_base)

    return f"-{converted}" if is_negative else converted
