"""Base conversion module with type hints."""
from typing import Union


def convert_base(
    number: Union[int, str],
    from_base: int,
    to_base: int
) -> str:
    """Convert a number from one base to another.
    
    Args:
        number: The number to convert (as int or str)
        from_base: The base to convert from (2-36)
        to_base: The base to convert to (2-36)
        
    Returns:
        str: The converted number as a string
        
    Raises:
        ValueError: If bases are out of range or number is invalid
    """
    if not isinstance(from_base, int) or not isinstance(to_base, int):
        raise ValueError("Bases must be integers")
    
    if from_base < 2 or from_base > 36:
        raise ValueError("from_base must be between 2 and 36")
    
    if to_base < 2 or to_base > 36:
        raise ValueError("to_base must be between 2 and 36")
    
    # Convert to decimal first
    if isinstance(number, str):
        number = number.strip().upper()
        decimal_value = int(number, from_base)
    else:
        decimal_value = int(number)
    
    # Handle zero case
    if decimal_value == 0:
        return "0"
    
    # Convert from decimal to target base
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""
    negative = decimal_value < 0
    decimal_value = abs(decimal_value)
    
    while decimal_value > 0:
        remainder = decimal_value % to_base
        result = digits[remainder] + result
        decimal_value //= to_base
    
    return "-" + result if negative else result


def convert_with_fractional(
    number: str,
    from_base: int,
    to_base: int,
    precision: int = 10
) -> str:
    """Convert a number with fractional part from one base to another.
    
    Args:
        number: The number to convert (with optional decimal point)
        from_base: The base to convert from (2-36)
        to_base: The base to convert to (2-36)
        precision: Number of decimal places in result (default 10)
        
    Returns:
        str: The converted number as a string
    """
    if '.' not in number:
        return convert_base(number, from_base, to_base)
    
    integer_part, fractional_part = number.split('.')
    
    # Convert integer part
    if integer_part == '' or integer_part == '-':
        converted_integer = '0'
        negative = integer_part == '-'
    else:
        converted_integer = convert_base(integer_part, from_base, to_base)
        negative = converted_integer.startswith('-')
        if negative:
            converted_integer = converted_integer[1:]
    
    # Convert fractional part
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    fractional_part = fractional_part.upper()
    
    # Convert fractional part to decimal
    decimal_fraction = 0.0
    for i, digit in enumerate(fractional_part):
        digit_value = digits.index(digit)
        decimal_fraction += digit_value / (from_base ** (i + 1))
    
    # Convert decimal fraction to target base
    converted_fractional = ""
    for _ in range(precision):
        decimal_fraction *= to_base
        digit_value = int(decimal_fraction)
        converted_fractional += digits[digit_value]
        decimal_fraction -= digit_value
        
        if decimal_fraction == 0:
            break
    
    result = converted_integer + '.' + converted_fractional
    return '-' + result if negative else result
