"""Base conversion module with type hints."""
from typing import Union, Optional


def convert_base(
    number: str,
    from_base: int,
    to_base: int,
    precision: Optional[int] = None
) -> str:
    """Convert a number from one base to another.
    
    Args:
        number: The number to convert as a string
        from_base: The base to convert from (2-36)
        to_base: The base to convert to (2-36)
        precision: Optional precision for fractional conversions
        
    Returns:
        The converted number as a string
        
    Raises:
        ValueError: If bases are invalid or number format is incorrect
    """
    if from_base < 2 or from_base > 36:
        raise ValueError(f"from_base must be between 2 and 36, got {from_base}")
    if to_base < 2 or to_base > 36:
        raise ValueError(f"to_base must be between 2 and 36, got {to_base}")
    
    # Handle negative numbers
    negative = False
    if number.startswith('-'):
        negative = True
        number = number[1:]
    
    # Split into integer and fractional parts
    parts = number.split('.')
    integer_part = parts[0] if parts[0] else '0'
    fractional_part = parts[1] if len(parts) > 1 else ''
    
    # Convert integer part to base 10
    decimal_value = int(integer_part, from_base)
    
    # Convert integer part to target base
    if decimal_value == 0:
        result = '0'
    else:
        digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        result = ''
        while decimal_value > 0:
            result = digits[decimal_value % to_base] + result
            decimal_value //= to_base
    
    # Handle fractional part if present
    if fractional_part:
        result += '.'
        # Convert fractional part to base 10
        frac_decimal = 0.0
        for i, digit in enumerate(fractional_part):
            digit_value = int(digit, from_base)
            frac_decimal += digit_value / (from_base ** (i + 1))
        
        # Convert fractional decimal to target base
        max_precision = precision if precision is not None else 10
        digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        for _ in range(max_precision):
            if frac_decimal == 0:
                break
            frac_decimal *= to_base
            digit = int(frac_decimal)
            result += digits[digit]
            frac_decimal -= digit
    
    return ('-' if negative else '') + result


def convert_base_simple(number: str, from_base: int, to_base: int) -> str:
    """Simple base conversion for integer numbers only.
    
    Args:
        number: The integer number to convert as a string
        from_base: The base to convert from (2-36)
        to_base: The base to convert to (2-36)
        
    Returns:
        The converted number as a string
    """
    decimal = int(number, from_base)
    
    if decimal == 0:
        return '0'
    
    digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    result = ''
    negative = decimal < 0
    decimal = abs(decimal)
    
    while decimal > 0:
        result = digits[decimal % to_base] + result
        decimal //= to_base
    
    return ('-' if negative else '') + result
