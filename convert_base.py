"""Base conversion utility with type hints."""

from typing import Union


def convert_base(
    number: str,
    from_base: int,
    to_base: int,
    precision: int = 10
) -> str:
    """Convert a number from one base to another.
    
    Args:
        number: The number to convert as a string
        from_base: The base to convert from (2-36)
        to_base: The base to convert to (2-36)
        precision: Number of decimal places for fractional parts
        
    Returns:
        The converted number as a string
        
    Raises:
        ValueError: If bases are out of range or number is invalid
    """
    if from_base < 2 or from_base > 36:
        raise ValueError(f"from_base must be between 2 and 36, got {from_base}")
    if to_base < 2 or to_base > 36:
        raise ValueError(f"to_base must be between 2 and 36, got {to_base}")
    
    # Handle negative numbers
    is_negative = number.startswith('-')
    if is_negative:
        number = number[1:]
    
    # Split into integer and fractional parts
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
    
    # Convert integer part from base 10 to target base
    if decimal_value == 0:
        result_integer = '0'
    else:
        digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        result_integer = ''
        temp = decimal_value
        while temp > 0:
            result_integer = digits[temp % to_base] + result_integer
            temp //= to_base
    
    # Handle fractional part if present
    result_fractional = ''
    if fractional_part:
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
        digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        for _ in range(precision):
            fractional_decimal *= to_base
            digit_value = int(fractional_decimal)
            result_fractional += digits[digit_value]
            fractional_decimal -= digit_value
            if fractional_decimal == 0:
                break
    
    # Combine results
    result = result_integer
    if result_fractional:
        result += '.' + result_fractional
    
    if is_negative:
        result = '-' + result
    
    return result
