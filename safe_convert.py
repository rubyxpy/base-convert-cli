"""safe_convert.py

Utility module that provides a safe wrapper around the base conversion logic
with thorough input validation.

Functions
---------
convert_safe(num_str: str, src_base: int, tgt_base: int) -> str
    Validates the inputs and then delegates to the underlying conversion
    implementation. Raises ``ValueError`` with a clear message if any input
    is invalid.
"""

from __future__ import annotations

import string
from typing import Tuple

# Import the core conversion function. This module is expected to exist in the
# repository and expose a ``convert`` function with the signature:
#   convert(number: str, source_base: int, target_base: int) -> str
# If the import fails, we raise an informative error so that developers know
# the dependency is missing.
try:
    from convert_base import convert as _core_convert
except Exception as exc:  # pragma: no cover – import errors are caught early
    raise ImportError(
        "convert_base module with a `convert` function is required for safe_convert."
    ) from exc

# ---------------------------------------------------------------------------
# Helper utilities
# ---------------------------------------------------------------------------
_DIGITS: Tuple[str, ...] = tuple(string.digits + string.ascii_uppercase)
_MAX_BASE = len(_DIGITS)  # Supports up to base 36 (0-9, A-Z)


def _is_valid_base(base: int) -> bool:
    """Return ``True`` if ``base`` is an integer between 2 and ``_MAX_BASE``.

    The function treats non‑integer inputs as invalid.
    """
    return isinstance(base, int) and 2 <= base <= _MAX_BASE


def _normalize_number(num_str: str) -> Tuple[str, bool]:
    """Return a tuple ``(cleaned, is_negative)``.

    ``cleaned`` is the uppercase representation of ``num_str`` stripped of any
    leading sign characters and surrounding whitespace. ``is_negative`` is a
    boolean indicating whether the original string represented a negative
    number.
    """
    stripped = num_str.strip()
    if stripped.startswith('-'):
        return stripped[1:].upper(), True
    if stripped.startswith('+'):
        return stripped[1:].upper(), False
    return stripped.upper(), False


def _validate_digits(cleaned: str, base: int) -> None:
    """Validate that every character in ``cleaned`` is a legal digit for ``base``.

    Raises ``ValueError`` with a helpful message on the first illegal character.
    """
    allowed = set(_DIGITS[:base])
    for idx, ch in enumerate(cleaned):
        if ch not in allowed:
            raise ValueError(
                f"Invalid digit '{ch}' at position {idx} for base {base}. "
                f"Allowed digits: {''.join(sorted(allowed))}."
            )


def convert_safe(num_str: str, src_base: int, tgt_base: int) -> str:
    """Safely convert ``num_str`` from ``src_base`` to ``tgt_base``.

    The function performs the following checks before delegating to the core
    conversion logic:

    1. ``src_base`` and ``tgt_base`` must be integers in the inclusive range
       ``[2, 36]``.
    2. ``num_str`` may optionally start with ``+`` or ``-``; the sign is
       preserved in the output.
    3. All characters (excluding the optional sign) must be valid digits for the
       source base.

    Parameters
    ----------
    num_str: str
        The number to convert. Case‑insensitive.
    src_base: int
        Base of ``num_str``.
    tgt_base: int
        Desired target base.

    Returns
    -------
    str
        The converted number as a string, preserving the sign if present.

    Raises
    ------
    ValueError
        If any validation step fails.
    """
    # Base validation
    if not _is_valid_base(src_base):
        raise ValueError(
            f"Source base must be an integer between 2 and {_MAX_BASE}, got {src_base}."
        )
    if not _is_valid_base(tgt_base):
        raise ValueError(
            f"Target base must be an integer between 2 and {_MAX_BASE}, got {tgt_base}."
        )

    # Normalise the number string (uppercase, strip whitespace, detect sign)
    cleaned, is_negative = _normalize_number(num_str)
    if not cleaned:
        raise ValueError("Input number string is empty after removing sign/whitespace.")

    # Validate the digit characters against the source base
    _validate_digits(cleaned, src_base)

    # Perform the actual conversion using the underlying library
    converted = _core_convert(cleaned, src_base, tgt_base)

    # Preserve the sign for negative numbers (positive numbers are left as‑is)
    return f"-{converted}" if is_negative else converted
