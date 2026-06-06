"""fractional_convert.py

Utility for converting numbers with fractional parts between arbitrary bases (up to base 36).

Provides a single public function ``convert_fractional`` which takes a string representation
of a number in ``source_base`` and returns its representation in ``target_base``.

The conversion is performed with a configurable ``precision`` for the fractional part
(default 12 digits).  The function raises ``ValueError`` for malformed inputs or unsupported
bases.
"""

import string
from typing import Tuple

# Digits for bases up to 36
_DIGITS = string.digits + string.ascii_uppercase


def _char_to_val(ch: str) -> int:
    """Convert a single digit character to its integer value.

    Supports ``0-9`` and ``A-Z`` (case‑insensitive). Raises ``ValueError`` for invalid characters.
    """
    ch = ch.upper()
    if ch not in _DIGITS:
        raise ValueError(f"Invalid digit character: {ch}")
    return _DIGITS.index(ch)


def _val_to_char(val: int) -> str:
    """Convert an integer value (0‑35) to its digit character.

    Raises ``ValueError`` if ``val`` is outside the allowable range.
    """
    if not (0 <= val < len(_DIGITS)):
        raise ValueError(f"Digit value out of range: {val}")
    return _DIGITS[val]


def _validate_bases(source_base: int, target_base: int) -> None:
    """Ensure bases are within the supported range (2‑36)."""
    for name, base in (("source_base", source_base), ("target_base", target_base)):
        if not (2 <= base <= 36):
            raise ValueError(f"{name} must be between 2 and 36 inclusive (got {base})")


def _split_number(num: str) -> Tuple[str, str]:
    """Split a number string into integer and fractional parts.

    Returns a tuple ``(int_part, frac_part)`` where ``frac_part`` may be an empty string.
    Raises ``ValueError`` if more than one decimal point is present.
    """
    if num.count('.') > 1:
        raise ValueError("Number contains multiple decimal points")
    if '.' in num:
        int_part, frac_part = num.split('.')
    else:
        int_part, frac_part = num, ''
    return int_part or '0', frac_part


def _convert_int_part(int_str: str, source_base: int, target_base: int) -> str:
    """Convert the integer portion of a number from ``source_base`` to ``target_base``.

    Handles the special case where the integer part is zero.
    """
    # Python's ``int`` handles bases up to 36 directly.
    value = int(int_str, source_base) if int_str else 0
    if value == 0:
        return '0'
    digits = []
    while value > 0:
        digits.append(_val_to_char(value % target_base))
        value //= target_base
    return ''.join(reversed(digits))


def _convert_fraction_to_decimal(frac_str: str, source_base: int) -> float:
    """Convert the fractional part (as a string) from ``source_base`` to a decimal ``float``.

    ``frac_str`` must contain only valid digit characters. The function does *not* perform
    any rounding; the resulting float may be subject to typical binary floating‑point
    inaccuracies, which are acceptable for the limited precision we later produce.
    """
    total = 0.0
    for i, ch in enumerate(frac_str, start=1):
        digit = _char_to_val(ch)
        if digit >= source_base:
            raise ValueError(f"Digit '{ch}' out of range for base {source_base}")
        total += digit / (source_base ** i)
    return total


def _convert_decimal_fraction_to_base(frac: float, target_base: int, precision: int) -> str:
    """Convert a decimal fraction (0 ≤ frac < 1) to ``target_base`` producing ``precision`` digits.

    The algorithm repeatedly multiplies the fraction by the target base, extracts the
    integer portion as the next digit, and continues with the new fractional remainder.
    """
    result = []
    for _ in range(precision):
        frac *= target_base
        digit = int(frac)
        result.append(_val_to_char(digit))
        frac -= digit
        if frac == 0:
            break
    return ''.join(result)


def convert_fractional(number: str, source_base: int, target_base: int, precision: int = 12) -> str:
    """Convert ``number`` from ``source_base`` to ``target_base`` handling fractional parts.

    Parameters
    ----------
    number:
        String representation of the number to convert. May contain a single ``'.'`` to
        separate integer and fractional components. Leading/trailing whitespace is ignored.
    source_base, target_base:
        Integer bases (2‑36) for the input and desired output.
    precision:
        Maximum number of digits to produce after the decimal point in the result.
        The default of 12 provides a reasonable trade‑off between accuracy and length.

    Returns
    -------
    str
        The converted number in ``target_base``. If the fractional conversion yields no
        digits (e.g., the fractional part is zero), the result omits the decimal point.
    """
    number = number.strip()
    _validate_bases(source_base, target_base)
    int_part_str, frac_part_str = _split_number(number)

    # Convert integer part
    converted_int = _convert_int_part(int_part_str, source_base, target_base)

    # If there is no fractional part, we are done.
    if not frac_part_str:
        return converted_int

    # Validate fractional digits and convert to decimal fraction.
    decimal_frac = _convert_fraction_to_decimal(frac_part_str, source_base)
    if decimal_frac == 0:
        return converted_int  # Fractional part is effectively zero.

    # Convert decimal fraction to target base with requested precision.
    converted_frac = _convert_decimal_fraction_to_base(decimal_frac, target_base, precision)
    # Remove trailing zeros for a cleaner representation (but keep at least one digit).
    converted_frac = converted_frac.rstrip('0') or '0'

    return f"{converted_int}.{converted_frac}"
