"""Core base conversion functionality."""

from typing import Optional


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
    
    number = number.strip()
    if not number:
        raise ValueError("Number cannot be empty")
    
    # Handle negative numbers
    negative = False
    if number.startswith('-'):
        negative = True
        number = number[1:]
    
    # Split into integer and fractional parts
    if '.' in number:
        integer_part, fractional_part = number.split('.', 1)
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
        digits = []
        temp = decimal_value
        while temp > 0:
            remainder = temp % to_base
            if remainder < 10:
                digits.append(str(remainder))
            else:
                digits.append(chr(ord('A') + remainder - 10))
            temp //= to_base
        result = ''.join(reversed(digits))
    
    # Handle fractional part if present
    if fractional_part:
        decimal_fraction = 0.0
        for i, digit in enumerate(fractional_part):
            if digit.isdigit():
                digit_value = int(digit)
            else:
                digit_value = ord(digit.upper()) - ord('A') + 10
            
            if digit_value >= from_base:
                raise ValueError(f"Invalid digit '{digit}' for base {from_base}")
            
            decimal_fraction += digit_value * (from_base ** -(i + 1))
        
        # Convert fractional part to target base
        if precision is None:
            precision = 10
        
        fractional_result = []
        temp_fraction = decimal_fraction
        for _ in range(precision):
            temp_fraction *= to_base
            digit_value = int(temp_fraction)
            if digit_value < 10:
                fractional_result.append(str(digit_value))
            else:
                fractional_result.append(chr(ord('A') + digit_value - 10))
            temp_fraction -= digit_value
            
            if temp_fraction == 0:
                break
        
        if fractional_result:
            result += '.' + ''.join(fractional_result)
    
    if negative:
        result = '-' + result
    
    return result
