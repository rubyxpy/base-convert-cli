"""Base conversion module with comprehensive type hints."""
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
        precision: Optional decimal precision for fractional parts
        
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
    is_negative: bool = number.startswith('-')
    if is_negative:
        number = number[1:]
    
    # Split into integer and fractional parts
    parts: list[str] = number.split('.')
    integer_part: str = parts[0] if parts else '0'
    fractional_part: str = parts[1] if len(parts) > 1 else ''
    
    # Convert integer part from source base to base 10
    decimal_value: int = int(integer_part, from_base) if integer_part else 0
    
    # Convert fractional part from source base to base 10
    fractional_value: float = 0.0
    if fractional_part:
        for i, digit in enumerate(fractional_part):
            digit_value: int = int(digit, from_base)
            fractional_value += digit_value * (from_base ** -(i + 1))
    
    # Convert integer part to target base
    if decimal_value == 0:
        result_integer: str = '0'
    else:
        digits: str = '0123456789abcdefghijklmnopqrstuvwxyz'
        result_digits: list[str] = []
        temp: int = decimal_value
        while temp > 0:
            result_digits.append(digits[temp % to_base])
            temp //= to_base
        result_integer = ''.join(reversed(result_digits))
    
    # Convert fractional part to target base
    result_fractional: str = ''
    if fractional_value > 0:
        max_precision: int = precision if precision is not None else 10
        temp_frac: float = fractional_value
        for _ in range(max_precision):
            temp_frac *= to_base
            digit_val: int = int(temp_frac)
            result_fractional += '0123456789abcdefghijklmnopqrstuvwxyz'[digit_val]
            temp_frac -= digit_val
            if temp_frac == 0:
                break
    
    # Combine parts
    result: str = result_integer
    if result_fractional:
        result += '.' + result_fractional
    
    if is_negative:
        result = '-' + result
    
    return result


def digit_to_value(digit: str) -> int:
    """Convert a digit character to its numeric value.
    
    Args:
        digit: A single character representing a digit (0-9, a-z, A-Z)
        
    Returns:
        The numeric value of the digit
        
    Raises:
        ValueError: If the digit is invalid
    """
    digit_lower: str = digit.lower()
    if '0' <= digit_lower <= '9':
        return ord(digit_lower) - ord('0')
    elif 'a' <= digit_lower <= 'z':
        return ord(digit_lower) - ord('a') + 10
    else:
        raise ValueError(f"Invalid digit: {digit}")


def value_to_digit(value: int) -> str:
    """Convert a numeric value to its digit character.
    
    Args:
        value: A numeric value (0-35)
        
    Returns:
        The character representing the digit
        
    Raises:
        ValueError: If the value is out of range
    """
    if value < 0 or value > 35:
        raise ValueError(f"Value must be between 0 and 35, got {value}")
    
    if value < 10:
        return chr(ord('0') + value)
    else:
        return chr(ord('a') + value - 10)
