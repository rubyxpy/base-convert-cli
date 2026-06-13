"""Base conversion utility with type hints."""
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
        ValueError: If bases are out of valid range or number is invalid
    """
    if not isinstance(from_base, int) or not isinstance(to_base, int):
        raise ValueError("Bases must be integers")
    
    if from_base < 2 or from_base > 36:
        raise ValueError(f"from_base must be between 2 and 36, got {from_base}")
    
    if to_base < 2 or to_base > 36:
        raise ValueError(f"to_base must be between 2 and 36, got {to_base}")
    
    # Convert to decimal first
    if isinstance(number, str):
        decimal_value = int(number, from_base)
    else:
        decimal_value = number
    
    # Handle zero case
    if decimal_value == 0:
        return "0"
    
    # Convert from decimal to target base
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""
    
    is_negative = decimal_value < 0
    decimal_value = abs(decimal_value)
    
    while decimal_value > 0:
        remainder = decimal_value % to_base
        result = digits[remainder] + result
        decimal_value //= to_base
    
    if is_negative:
        result = "-" + result
    
    return result


def get_digit_value(digit: str) -> int:
    """Convert a digit character to its numeric value.
    
    Args:
        digit: A single character representing a digit (0-9, A-Z)
        
    Returns:
        int: The numeric value of the digit
        
    Raises:
        ValueError: If digit is not valid
    """
    digit = digit.upper()
    if '0' <= digit <= '9':
        return ord(digit) - ord('0')
    elif 'A' <= digit <= 'Z':
        return ord(digit) - ord('A') + 10
    else:
        raise ValueError(f"Invalid digit: {digit}")
