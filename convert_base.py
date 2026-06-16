"""Base conversion utilities with type hints."""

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
        precision: Optional precision for fractional parts
        
    Returns:
        The converted number as a string
        
    Raises:
        ValueError: If bases are invalid or number is malformed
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
    
    # Split integer and fractional parts
    if '.' in number:
        integer_part, fractional_part = number.split('.')
    else:
        integer_part = number
        fractional_part = ''
    
    # Convert integer part to base 10
    decimal_value = 0
    for digit in integer_part:
        if digit.isdigit():
            digit_value = int(digit)
        else:
            digit_value = ord(digit.upper()) - ord('A') + 10
        
        if digit_value >= from_base:
            raise ValueError(f"Invalid digit '{digit}' for base {from_base}")
        
        decimal_value = decimal_value * from_base + digit_value
    
    # Convert integer part to target base
    if decimal_value == 0:
        result = '0'
    else:
        result = ''
        temp = decimal_value
        while temp > 0:
            remainder = temp % to_base
            if remainder < 10:
                result = str(remainder) + result
            else:
                result = chr(ord('A') + remainder - 10) + result
            temp //= to_base
    
    # Handle fractional part if present
    if fractional_part:
        result += '.'
        
        # Convert fractional part to base 10
        fractional_decimal = 0.0
        for i, digit in enumerate(fractional_part):
            if digit.isdigit():
                digit_value = int(digit)
            else:
                digit_value = ord(digit.upper()) - ord('A') + 10
            
            if digit_value >= from_base:
                raise ValueError(f"Invalid digit '{digit}' for base {from_base}")
            
            fractional_decimal += digit_value / (from_base ** (i + 1))
        
        # Convert fractional part to target base
        max_precision = precision if precision else 10
        for _ in range(max_precision):
            fractional_decimal *= to_base
            digit_value = int(fractional_decimal)
            
            if digit_value < 10:
                result += str(digit_value)
            else:
                result += chr(ord('A') + digit_value - 10)
            
            fractional_decimal -= digit_value
            
            if fractional_decimal == 0:
                break
    
    if negative:
        result = '-' + result
    
    return result


def get_digit_value(digit: str, base: int) -> int:
    """Get the numeric value of a digit character in a given base.
    
    Args:
        digit: Single character digit
        base: The base system (2-36)
        
    Returns:
        The numeric value of the digit
        
    Raises:
        ValueError: If digit is invalid for the given base
    """
    if digit.isdigit():
        value = int(digit)
    else:
        value = ord(digit.upper()) - ord('A') + 10
    
    if value >= base:
        raise ValueError(f"Invalid digit '{digit}' for base {base}")
    
    return value


def digit_to_char(value: int) -> str:
    """Convert a numeric value to its character representation.
    
    Args:
        value: Numeric value (0-35)
        
    Returns:
        Character representation of the value
    """
    if value < 10:
        return str(value)
    else:
        return chr(ord('A') + value - 10)
