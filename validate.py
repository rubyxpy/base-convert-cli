"""Validation utilities for base conversion.

This module provides functions to validate numeric strings against a given base.
It now accepts both uppercase and lowercase digit characters, fixing issue #36.
"""

import string
from typing import Any

# Digits used for bases up to 36. 0‑9 then A‑Z.
_DIGITS = string.digits + string.ascii_uppercase

__all__ = [
    "is_valid_digit",
    "validate_number",
]


def _normalize_char(ch: str) -> str:
    """Return the uppercase representation of a digit character.

    Args:
        ch: A single character representing a digit.

    Returns:
        The uppercase version of ``ch``.
    """
    return ch.upper()


def is_valid_digit(ch: str, base: int) -> bool:
    """Return ``True`` if ``ch`` is a valid digit for the given ``base``.

    The check is case‑insensitive, allowing both ``"a"`` and ``"A"`` for
    bases greater than ten.

    Args:
        ch: A single character.
        base: The numeric base (2 ≤ base ≤ 36).

    Returns:
        ``True`` if ``ch`` is a valid digit for ``base``; otherwise ``False``.
    """
    if not isinstance(ch, str) or len(ch) != 1:
        return False
    if not (2 <= base <= len(_DIGITS)):
        raise ValueError("base must be between 2 and 36 inclusive")
    return _normalize_char(ch) in _DIGITS[:base]


def validate_number(num_str: str, base: int) -> None:
    """Validate that ``num_str`` contains only digits valid for ``base``.

    Raises a ``ValueError`` if an invalid character is found.

    Args:
        num_str: The number string to validate.
        base: The numeric base (2 ≤ base ≤ 36).
    """
    if not isinstance(num_str, str):
        raise TypeError("num_str must be a string")
    if not isinstance(base, int):
        raise TypeError("base must be an integer")
    if not (2 <= base <= len(_DIGITS)):
        raise ValueError("base must be between 2 and 36 inclusive")

    for idx, ch in enumerate(num_str):
        if not is_valid_digit(ch, base):
            raise ValueError(
                f"Invalid digit '{ch}' at position {idx} for base {base}"
            )
