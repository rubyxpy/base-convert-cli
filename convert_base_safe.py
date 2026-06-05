"""Utility wrapper for safe base conversion.

This module provides a `convert_safe` function that validates the inputs
(number and base) before delegating to the existing `convert` implementation
found in `convert_base.py`. The validation ensures that the base is an integer
between 2 and 36 (inclusive) and that the number is an integer. If the inputs
are invalid, a clear `ValueError` is raised.
"""

from __future__ import annotations

from typing import Any

# Import the original conversion function. Adjust the import path if the
# function name differs.
try:
    from convert_base import convert  # type: ignore
except ImportError as exc:
    raise ImportError(
        "The `convert` function could not be imported from `convert_base`. "
        "Ensure that `convert_base.py` defines a `convert` callable."
    ) from exc


def _validate_base(base: Any) -> int:
    """Validate that *base* is an integer between 2 and 36.

    Parameters
    ----------
    base: Any
        The base to validate.

    Returns
    -------
    int
        The validated base as an integer.

    Raises
    ------
    ValueError
        If *base* is not an integer or is outside the allowed range.
    """
    if not isinstance(base, int):
        raise ValueError(f"Base must be an integer, got {type(base).__name__}.")
    if base < 2 or base > 36:
        raise ValueError("Base must be between 2 and 36 (inclusive).")
    return base


def _validate_number(num: Any) -> int:
    """Validate that *num* is an integer.

    Parameters
    ----------
    num: Any
        The number to validate.

    Returns
    -------
    int
        The validated number as an integer.

    Raises
    ------
    ValueError
        If *num* is not an integer.
    """
    if not isinstance(num, int):
        raise ValueError(f"Number must be an integer, got {type(num).__name__}.")
    return num


def convert_safe(num: Any, base: Any) -> str:
    """Safely convert *num* to a string representation in the given *base*.

    This function first validates the inputs and then calls the original
    `convert` function from ``convert_base``.

    Parameters
    ----------
    num: Any
        The integer number to convert.
    base: Any
        The target base (integer between 2 and 36).

    Returns
    -------
    str
        The number represented in the specified base.

    Raises
    ------
    ValueError
        If either ``num`` or ``base`` fails validation.
    """
    validated_num = _validate_number(num)
    validated_base = _validate_base(base)
    return convert(validated_num, validated_base)

__all__ = ["convert_safe"]
