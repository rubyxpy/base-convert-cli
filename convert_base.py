import string

# Mapping for digits beyond 9 (e.g., 10 -> 'A', 11 -> 'B', ... up to base 36)
_DIGITS = string.digits + string.ascii_uppercase

def _char_to_value(ch: str) -> int:
    """Convert a single character to its numeric value.

    Supports 0-9 and A-Z (case‑insensitive). Raises ``ValueError`` for invalid characters.
    """
    ch = ch.upper()
    if ch not in _DIGITS:
        raise ValueError(f"Invalid digit '{ch}' for conversion.")
    return _DIGITS.index(ch)

def _value_to_char(val: int) -> str:
    """Convert a numeric value (0‑35) back to its character representation.

    ``val`` must be in the range ``0 <= val < 36``.
    """
    if not (0 <= val < len(_DIGITS)):
        raise ValueError(f"Value '{val}' out of range for digit conversion.")
    return _DIGITS[val]

def _validate_base(base: int) -> None:
    """Validate that ``base`` is an integer between 2 and 36 (inclusive)."""
    if not isinstance(base, int):
        raise TypeError(f"Base must be an integer, got {type(base).__name__}.")
    if not (2 <= base <= 36):
        raise ValueError(f"Base must be between 2 and 36 inclusive, got {base}.")

def convert(num_str: str, from_base: int, to_base: int) -> str:
    """Convert ``num_str`` from ``from_base`` to ``to_base``.

    Handles optional leading ``+``/``-`` signs and preserves the sign in the result.
    Zero is always returned as ``"0"`` (no sign). Supports bases up to 36 using
    alphanumeric digits.
    """
    # Validate bases early
    _validate_base(from_base)
    _validate_base(to_base)

    if not isinstance(num_str, str):
        raise TypeError(f"num_str must be a string, got {type(num_str).__name__}.")

    # Strip whitespace
    num_str = num_str.strip()
    if not num_str:
        raise ValueError("num_str cannot be empty.")

    # Detect sign
    sign = ''
    if num_str[0] in '+-':
        sign = num_str[0]
        num_str = num_str[1:]

    # After stripping sign, ensure there are still digits
    if not num_str:
        raise ValueError("num_str must contain digits after sign.")

    # Convert to integer (base ``from_base``)
    # Use custom conversion to avoid built‑in int() limitations on large bases
    value = 0
    for ch in num_str:
        digit = _char_to_value(ch)
        if digit >= from_base:
            raise ValueError(f"Digit '{ch}' not valid for base {from_base}.")
        value = value * from_base + digit

    # Zero handling – always return "0" without sign
    if value == 0:
        return '0'

    # Apply sign for negative numbers
    if sign == '-':
        value = -value

    # Convert absolute value to target base representation
    abs_val = abs(value)
    out_digits = []
    while abs_val > 0:
        out_digits.append(_value_to_char(abs_val % to_base))
        abs_val //= to_base
    # Digits are collected in reverse order
    result = ''.join(reversed(out_digits))

    # Prepend sign if original number was negative
    if value < 0:
        result = '-' + result
    return result
