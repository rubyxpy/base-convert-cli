"""Base conversion module with type hints."""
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
        precision: Number of digits after decimal point for fractional parts
        
    Returns:
        The converted number as a string
        
    Raises:
        ValueError: If bases are out of valid range or number is invalid
    """
    if not (2 <= from_base <= 36 and 2 <= to_base <= 36):
        raise ValueError("Bases must be between 2 and 36")
    
    # Handle negative numbers
    if number.startswith('-'):
        return '-' + convert_base(number[1:], from_base, to_base, precision)
    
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
    
    # Convert integer part to target base
    if decimal_value == 0:
        result_integer = '0'
    else:
        result_integer = ''
        temp = decimal_value
        while temp > 0:
            remainder = temp % to_base
            if remainder < 10:
                result_integer = str(remainder) + result_integer
            else:
                result_integer = chr(ord('A') + remainder - 10) + result_integer
            temp //= to_base
    
    # Handle fractional part if present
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
        result_fractional = ''
        for _ in range(precision):
            fractional_decimal *= to_base
            digit_value = int(fractional_decimal)
            if digit_value < 10:
                result_fractional += str(digit_value)
            else:
                result_fractional += chr(ord('A') + digit_value - 10)
            fractional_decimal -= digit_value
        
        return result_integer + '.' + result_fractional
    
    return result_integer


def validate_number(number: str, base: int) -> bool:
    """Validate if a number is valid for a given base.
    
    Args:
        number: The number to validate as a string
        base: The base to validate against (2-36)
        
    Returns:
        True if valid, False otherwise
    """
    if not number:
        return False
    
    # Remove negative sign if present
    if number.startswith('-'):
        number = number[1:]
    
    # Split by decimal point
    parts = number.split('.')
    if len(parts) > 2:
        return False
    
    # Check all digits
    for part in parts:
        if not part:
            return False
        for digit in part:
            if digit.isdigit():
                digit_value = int(digit)
            elif digit.isalpha():
                digit_value = ord(digit.upper()) - ord('A') + 10
            else:
                return False
            
            if digit_value >= base:
                return False
    
    return True
