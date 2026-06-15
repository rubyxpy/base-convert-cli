"""Base conversion module with type hints."""
from typing import Union


def convert_base(
    number: Union[int, str],
    from_base: int,
    to_base: int
) -> str:
    """Convert a number from one base to another.
    
    Args:
        number: The number to convert (as int or string)
        from_base: The base to convert from (2-36)
        to_base: The base to convert to (2-36)
        
    Returns:
        The converted number as a string
        
    Raises:
        ValueError: If bases are invalid or number is invalid for the given base
    """
    if from_base < 2 or from_base > 36:
        raise ValueError(f"from_base must be between 2 and 36, got {from_base}")
    if to_base < 2 or to_base > 36:
        raise ValueError(f"to_base must be between 2 and 36, got {to_base}")
    
    # Convert string number to integer in from_base
    try:
        decimal_value = int(str(number), from_base)
    except ValueError as e:
        raise ValueError(f"Invalid number '{number}' for base {from_base}") from e
    
    # Handle zero case
    if decimal_value == 0:
        return "0"
    
    # Convert decimal to to_base
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""
    negative = decimal_value < 0
    decimal_value = abs(decimal_value)
    
    while decimal_value > 0:
        remainder = decimal_value % to_base
        result = digits[remainder] + result
        decimal_value //= to_base
    
    return ("-" + result) if negative else result


def convert_with_fractional(
    number: str,
    from_base: int,
    to_base: int,
    precision: int = 10
) -> str:
    """Convert a number with fractional part from one base to another.
    
    Args:
        number: The number to convert (may include decimal point)
        from_base: The base to convert from (2-36)
        to_base: The base to convert to (2-36)
        precision: Number of digits after decimal point in result
        
    Returns:
        The converted number as a string
        
    Raises:
        ValueError: If bases are invalid or number is invalid for the given base
    """
    if "." not in number:
        return convert_base(number, from_base, to_base)
    
    integer_part, fractional_part = number.split(".")
    
    # Convert integer part
    if integer_part == "" or integer_part == "-":
        converted_integer = "0"
        negative = integer_part == "-"
    else:
        converted_integer = convert_base(integer_part, from_base, to_base)
        negative = converted_integer.startswith("-")
        if negative:
            converted_integer = converted_integer[1:]
    
    # Convert fractional part
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    fractional_value = 0.0
    
    for i, digit_char in enumerate(fractional_part.upper()):
        digit_value = digits.index(digit_char)
        if digit_value >= from_base:
            raise ValueError(f"Invalid digit '{digit_char}' for base {from_base}")
        fractional_value += digit_value / (from_base ** (i + 1))
    
    # Convert fractional value to to_base
    converted_fractional = ""
    for _ in range(precision):
        fractional_value *= to_base
        digit = int(fractional_value)
        converted_fractional += digits[digit]
        fractional_value -= digit
        if fractional_value == 0:
            break
    
    result = converted_integer + "." + converted_fractional if converted_fractional else converted_integer
    return ("-" + result) if negative else result
