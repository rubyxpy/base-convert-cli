"""Utility module for converting numbers between arbitrary bases.

This module provides a single public function :func:`convert_base` which
converts a string representation of an integer from one base to another.
It supports bases from 2 up to 36 and handles optional leading ``+`` or ``-``
signs. Digits greater than ``9`` are represented by the letters ``A``‑``Z``
(case‑insensitive).

The implementation is deliberately defensive – it validates the input
characters against the source base and raises a clear ``ValueError`` if an
invalid digit is encountered. This behaviour matches the expectations of the
unit tests in ``test_convert.py`` and fixes bugs where the previous ad‑hoc
conversion logic accepted illegal characters or produced incorrect results
for negative numbers.
"""

from __future__ import annotations

import string
from typing import Final

# Digits used for bases up to 36.
_DIGITS: Final = string.digits + string.ascii_uppercase


def _char_to_value(ch: str) -> int:
    """Return the numeric value of a single digit character.

    ``ch`` may be a digit ``0``‑``9`` or a letter ``A``‑``Z`` (case‑insensitive).
    A ``ValueError`` is raised for any other character.
    """
    ch = ch.upper()
    if ch not in _DIGITS:
        raise ValueError(f"Invalid digit character: {ch!r}")
    return _DIGITS.index(ch)


def _value_to_char(val: int) -> str:
    """Return the character representation of a numeric value (0‑35)."""
    if not (0 <= val < len(_DIGITS)):
        raise ValueError(f"Value out of range for digit conversion: {val}")
    return _DIGITS[val]


def _validate_and_parse(num_str: str, base: int) -> int:
    """Validate ``num_str`` for the given ``base`` and return its integer value.

    This mirrors ``int(num_str, base)`` but provides a custom error message that
    is easier to test against. It also ensures the base is within the supported
    range.
    """
    if not (2 <= base <= 36):
        raise ValueError(f"Base must be between 2 and 36 inclusive, got {base}")

    if not num_str:
        raise ValueError("Number string cannot be empty")

    # Handle optional sign.
    sign = 1
    if num_str[0] in "+-":
        if num_str[0] == "-":
            sign = -1
        num_str = num_str[1:]
        if not num_str:
            raise ValueError("Sign provided without digits")

    # Validate each character.
    total = 0
    for ch in num_str:
        value = _char_to_value(ch)
        if value >= base:
            raise ValueError(
                f"Digit {ch!r} is not valid for base {base} (max digit {_value_to_char(base - 1)})"
            )
        total = total * base + value
    return sign * total


def _int_to_base(value: int, base: int) -> str:
    """Convert a non‑negative integer ``value`` to a string in ``base``.

    ``base`` must be between 2 and 36. The result uses uppercase letters for
    digits above 9. ``0`` is represented as ``"0"``.
    """
    if not (2 <= base <= 36):
        raise ValueError(f"Base must be between 2 and 36 inclusive, got {base}")
    if value == 0:
        return "0"
    digits: list[str] = []
    while value > 0:
        value, rem = divmod(value, base)
        digits.append(_value_to_char(rem))
    return "".join(reversed(digits))


def convert_base(num_str: str, from_base: int, to_base: int) -> str:
    """Convert ``num_str`` from ``from_base`` to ``to_base``.

    Parameters
    ----------
    num_str:
        String representation of the integer in ``from_base``. May include a
        leading ``+`` or ``-`` sign.
    from_base:
        The base of ``num_str`` (2‑36).
    to_base:
        Desired output base (2‑36).

    Returns
    -------
    str
        The number expressed in ``to_base`` using uppercase digits.
    """
    # Parse the input respecting sign and base validation.
    integer_value = _validate_and_parse(num_str, from_base)

    # Preserve sign for the output.
    sign = "-" if integer_value < 0 else ""
    abs_value = abs(integer_value)

    # Convert absolute value to target base.
    converted = _int_to_base(abs_value, to_base)
    return f"{sign}{converted}"

__all__: list[str] = ["convert_base"]
