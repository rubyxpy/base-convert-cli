"""Base conversion module with type hints."""
from typing import Union, Optional


def convert_base(
    number: Union[int, str],
    from_base: int,
    to_base: int,
    precision: Optional[int] = None
) -> str:
    """Convert a number from one base to another.
    
    Args:
        number: The number to convert (int or str)
        from_base: The base to convert from (2-36)
        to_base: The base to convert to (2-36)
        precision: Optional precision for fractional parts
        
    Returns:
        The converted number as a string
        
    Raises:
        ValueError: If bases are invalid or number format is incorrect
    """
    if not isinstance(from_base, int) or not isinstance(to_base, int):
        raise ValueError("Bases must be integers")
    
    if from_base < 2 or from_base > 36 or to_base < 2 or to_base > 36:
        raise ValueError("Bases must be between 2 and 36")
    
    # Convert to string if int
    if isinstance(number, int):
        number = str(number)
    
    # Handle negative numbers
    is_negative = False
    if number.startswith('-'):
        is_negative = True
        number = number[1:]
    
    # Handle fractional numbers
    if '.' in number:
        integer_part, fractional_part = number.split('.')
    else:
        integer_part = number
        fractional_part = ''
    
    # Convert integer part from source base to decimal
    decimal_value = 0
    for digit in integer_part:
        if digit.isdigit():
            digit_value = int(digit)
        else:
            digit_value = ord(digit.upper()) - ord('A') + 10
        
        if digit_value >= from_base:
            raise ValueError(f"Invalid digit '{digit}' for base {from_base}")
        
        decimal_value = decimal_value * from_base + digit_value
    
    # Convert decimal to target base (integer part)
    if decimal_value == 0:
        result = '0'
    else:
        digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        result = ''
        while decimal_value > 0:
            remainder = decimal_value % to_base
            result = digits[remainder] + result
            decimal_value //= to_base
    
    # Handle fractional part if present
    if fractional_part:
        # Convert fractional part from source base to decimal
        fractional_decimal = 0.0
        for i, digit in enumerate(fractional_part):
            if digit.isdigit():
                digit_value = int(digit)
            else:
                digit_value = ord(digit.upper()) - ord('A') + 10
            
            if digit_value >= from_base:
                raise ValueError(f"Invalid digit '{digit}' for base {from_base}")
            
            fractional_decimal += digit_value * (from_base ** -(i + 1))
        
        # Convert fractional decimal to target base
        result += '.'
        max_precision = precision if precision else 10
        for _ in range(max_precision):
            fractional_decimal *= to_base
            digit_value = int(fractional_decimal)
            result += '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'[digit_value]
            fractional_decimal -= digit_value
            if fractional_decimal == 0:
                break
    
    if is_negative:
        result = '-' + result
    
    return result
