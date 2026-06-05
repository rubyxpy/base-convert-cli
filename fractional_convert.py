'''fractional_convert.py

Utility module for converting numbers with fractional parts between arbitrary bases (2‑36).

Provides a single public function ``convert_fractional`` which accepts a string representation
of a number (e.g. "-101.101"), the source base, the target base, and an optional precision
for the fractional part. The function returns the converted number as a string.

The implementation handles:
* Positive and negative numbers.
* Zero (both integer and fractional parts).
* Bases from 2 up to 36 using the characters 0‑9 and A‑Z (case‑insensitive).
* Adjustable precision for the fractional part (default 10 digits).
''' 

import string

# Digits for bases up to 36
_DIGITS = string.digits + string.ascii_uppercase
_DIGIT_MAP = {ch: i for i, ch in enumerate(_DIGITS)}

def _char_to_value(ch: str) -> int:
    """Convert a single base‑digit character to its integer value.
    Raises ``ValueError`` if the character is not a valid digit.
    """
    ch = ch.upper()
    if ch not in _DIGIT_MAP:
        raise ValueError(f"Invalid digit character '{ch}'.")
    return _DIGIT_MAP[ch]

def _value_to_char(val: int) -> str:
    """Convert an integer value (0‑35) to its corresponding base‑digit character.
    Raises ``ValueError`` if the value is out of range.
    """
    if not (0 <= val < len(_DIGITS)):
        raise ValueError(f"Value {val} cannot be represented as a single digit.")
    return _DIGITS[val]

def _validate_base(base: int) -> None:
    if not (2 <= base <= 36):
        raise ValueError("Base must be between 2 and 36 inclusive.")

def _parse_number(num_str: str) -> tuple[bool, str, str]:
    """Parse *num_str* into sign, integer part and fractional part strings.
    Returns a tuple ``(is_negative, int_part, frac_part)`` where *int_part* and
    *frac_part* contain only digit characters (no sign or decimal point).
    """
    num_str = num_str.strip()
    if not num_str:
        raise ValueError("Empty number string.")
    is_negative = num_str.startswith('-')
    if is_negative:
        num_str = num_str[1:]
    # Split on decimal point
    if '.' in num_str:
        int_part, frac_part = num_str.split('.', 1)
    else:
        int_part, frac_part = num_str, ''
    # Empty integer part is treated as '0'
    int_part = int_part or '0'
    # Fractional part may be empty
    return is_negative, int_part.upper(), frac_part.upper()

def _int_to_decimal(int_part: str, src_base: int) -> int:
    """Convert the integer part from *src_base* to a decimal integer.
    ``int_part`` must consist only of valid digit characters for *src_base*.
    """
    value = 0
    for ch in int_part:
        digit = _char_to_value(ch)
        if digit >= src_base:
            raise ValueError(f"Digit '{ch}' out of range for base {src_base}.")
        value = value * src_base + digit
    return value

def _decimal_to_int(value: int, tgt_base: int) -> str:
    """Convert a non‑negative decimal integer *value* to the target base as a string.
    Returns '0' if *value* is zero.
    """
    if value == 0:
        return '0'
    digits = []
    while value > 0:
        value, rem = divmod(value, tgt_base)
        digits.append(_value_to_char(rem))
    return ''.join(reversed(digits))

def _fraction_to_decimal(frac_part: str, src_base: int) -> float:
    """Convert the fractional part from *src_base* to a decimal float.
    The result is the exact rational value represented by the digits.
    """
    fraction = 0.0
    divisor = src_base
    for ch in frac_part:
        digit = _char_to_value(ch)
        if digit >= src_base:
            raise ValueError(f"Digit '{ch}' out of range for base {src_base}.")
        fraction += digit / divisor
        divisor *= src_base
    return fraction

def _decimal_to_fraction(frac: float, tgt_base: int, precision: int) -> str:
    """Convert a decimal fractional value *frac* (0 ≤ frac < 1) to *tgt_base*.
    The conversion uses repeated multiplication and extracts the integer part each step.
    The resulting string has at most *precision* digits; trailing zeros are stripped
    unless the fraction is exactly zero, in which case an empty string is returned.
    """
    if not (0 <= frac < 1):
        raise ValueError("Fractional part must be in the range [0, 1).")
    if precision <= 0:
        return ''
    digits = []
    for _ in range(precision):
        frac *= tgt_base
        digit = int(frac)
        digits.append(_value_to_char(digit))
        frac -= digit
        if frac == 0:
            break
    # Strip trailing zeros for a cleaner representation
    while digits and digits[-1] == '0':
        digits.pop()
    return ''.join(digits)

def convert_fractional(num_str: str, src_base: int, tgt_base: int, precision: int = 10) -> str:
    """Convert *num_str* from *src_base* to *tgt_base*, preserving a fractional part.

    Parameters
    ----------
    num_str: str
        String representation of the number, optionally prefixed with ``-`` and/or
        containing a decimal point ``.`` separating integer and fractional parts.
    src_base: int
        Base of the input number (2‑36).
    tgt_base: int
        Desired output base (2‑36).
    precision: int, optional
        Maximum number of digits after the decimal point in the result (default 10).

    Returns
    -------
    str
        The converted number in *tgt_base*. The fractional part is omitted if it
        evaluates to zero or if *precision* is zero.
    """
    _validate_base(src_base)
    _validate_base(tgt_base)
    if precision < 0:
        raise ValueError("Precision must be non‑negative.")

    is_negative, int_part, frac_part = _parse_number(num_str)

    # Convert integer part
    decimal_int = _int_to_decimal(int_part, src_base)
    tgt_int_str = _decimal_to_int(decimal_int, tgt_base)

    # Convert fractional part (if any)
    if frac_part:
        decimal_frac = _fraction_to_decimal(frac_part, src_base)
        tgt_frac_str = _decimal_to_fraction(decimal_frac, tgt_base, precision)
    else:
        tgt_frac_str = ''

    # Assemble result
    result = ('-' if is_negative and (tgt_int_str != '0' or tgt_frac_str) else '') + tgt_int_str
    if tgt_frac_str:
        result += '.' + tgt_frac_str
    return result

# Simple manual test when the module is executed directly
if __name__ == '__main__':
    examples = [
        ('101.101', 2, 10),  # binary -> decimal
        ('-FF.A', 16, 2),    # hex -> binary
        ('123.456', 10, 8),  # decimal -> octal
        ('0.1', 10, 2, 5),   # decimal fraction 0.1 -> binary (limited precision)
    ]
    for ex in examples:
        num, src, tgt, *prec = ex
        prec = prec[0] if prec else 10
        print(f"{num} (base {src}) -> {convert_fractional(num, src, tgt, prec)} (base {tgt})")
