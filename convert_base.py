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
        precision: Optional precision for fractional parts
        
    Returns:
        The converted number as a string
        
    Raises:
        ValueError: If bases are invalid or number format is incorrect
    """
    if from_base < 2 or from_base > 36:
        raise ValueError(f"from_base must be between 2 and 36, got {from_base}")
    if to_base < 2 or to_base > 36:
        raise ValueError(f"to_base must be between 2 and 36, got {to_base}")
    
    number = number.strip()
    if not number:
        raise ValueError("Number cannot be empty")
    
    # Handle negative numbers
    is_negative = number.startswith('-')
    if is_negative:
        number = number[1:]
    
    # Split into integer and fractional parts
    if '.' in number:
        integer_part, fractional_part = number.split('.', 1)
    else:
        integer_part = number
        fractional_part = ''
    
    # Convert integer part to base 10
    if integer_part:
        decimal_value = int(integer_part, from_base)
    else:
        decimal_value = 0
    
    # Convert integer part to target base
    if decimal_value == 0:
        result = '0'
    else:
        digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        result = ''
        temp = decimal_value
        while temp > 0:
            result = digits[temp % to_base] + result
            temp //= to_base
    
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
            frac_decimal *= to_base
            digit_value = int(frac_decimal)
            result += digits[digit_value]
            frac_decimal -= digit_value
            if frac_decimal == 0:
                break
    
    return ('-' + result) if is_negative else result


def get_digit_value(digit: str) -> int:
    """Convert a digit character to its numeric value.
    
    Args:
        digit: A single digit character (0-9, A-Z)
        
    Returns:
        The numeric value of the digit
        
    Raises:
        ValueError: If digit is invalid
    """
    digit = digit.upper()
    if '0' <= digit <= '9':
        return ord(digit) - ord('0')
    elif 'A' <= digit <= 'Z':
        return ord(digit) - ord('A') + 10
    else:
        raise ValueError(f"Invalid digit: {digit}")


def get_digit_char(value: int) -> str:
    """Convert a numeric value to its digit character.
    
    Args:
        value: A numeric value (0-35)
        
    Returns:
        The digit character representing the value
        
    Raises:
        ValueError: If value is out of range
    """
    if 0 <= value <= 9:
        return chr(ord('0') + value)
    elif 10 <= value <= 35:
        return chr(ord('A') + value - 10)
    else:
        raise ValueError(f"Value out of range: {value}")
