"""Base conversion utilities with type hints."""
from typing import Union, Optional


def convert_base(
    number: Union[int, str],
    from_base: int,
    to_base: int,
    precision: Optional[int] = None
) -> str:
    """Convert a number from one base to another.
    
    Args:
        number: The number to convert (int or string representation)
        from_base: The base to convert from (2-36)
        to_base: The base to convert to (2-36)
        precision: Optional precision for fractional parts
        
    Returns:
        String representation of the converted number
        
    Raises:
        ValueError: If bases are invalid or number is malformed
    """
    if not isinstance(from_base, int) or not isinstance(to_base, int):
        raise ValueError("Bases must be integers")
    
    if not (2 <= from_base <= 36) or not (2 <= to_base <= 36):
        raise ValueError("Bases must be between 2 and 36")
    
    # Convert number to string for processing
    num_str = str(number)
    
    # Handle negative numbers
    is_negative = num_str.startswith('-')
    if is_negative:
        num_str = num_str[1:]
    
    # Split into integer and fractional parts
    parts = num_str.split('.')
    integer_part = parts[0] if parts else '0'
    fractional_part = parts[1] if len(parts) > 1 else ''
    
    # Convert integer part to base 10
    decimal_value = int(integer_part, from_base) if integer_part else 0
    
    # Convert fractional part to base 10
    frac_value = 0.0
    if fractional_part:
        for i, digit in enumerate(fractional_part, 1):
            digit_val = int(digit, from_base)
            frac_value += digit_val / (from_base ** i)
    
    # Convert integer part to target base
    if decimal_value == 0:
        result_integer = '0'
    else:
        digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        result_integer = ''
        temp = decimal_value
        while temp > 0:
            result_integer = digits[temp % to_base] + result_integer
            temp //= to_base
    
    # Convert fractional part to target base
    result_fractional = ''
    if frac_value > 0:
        digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        max_precision = precision if precision is not None else 10
        temp_frac = frac_value
        
        for _ in range(max_precision):
            temp_frac *= to_base
            digit = int(temp_frac)
            result_fractional += digits[digit]
            temp_frac -= digit
            
            if temp_frac == 0:
                break
    
    # Combine parts
    result = result_integer
    if result_fractional:
        result += '.' + result_fractional
    
    if is_negative:
        result = '-' + result
    
    return result


def validate_number(number: str, base: int) -> bool:
    """Validate if a number string is valid for the given base.
    
    Args:
        number: The number string to validate
        base: The base to validate against (2-36)
        
    Returns:
        True if valid, False otherwise
    """
    if not isinstance(number, str) or not isinstance(base, int):
        return False
    
    if not (2 <= base <= 36):
        return False
    
    # Remove negative sign if present
    num_str = number[1:] if number.startswith('-') else number
    
    # Split by decimal point
    parts = num_str.split('.')
    if len(parts) > 2:
        return False
    
    valid_chars = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'[:base]
    
    for part in parts:
        if not part:  # Empty part
            return False
        for char in part.upper():
            if char not in valid_chars:
                return False
    
    return True