"""Base conversion module with type hints."""
from typing import Union


def convert_base(
    number: Union[int, str],
    from_base: int,
    to_base: int
) -> str:
    """
    Convert a number from one base to another.
    
    Args:
        number: The number to convert (as int or string)
        from_base: The base to convert from (2-36)
        to_base: The base to convert to (2-36)
        
    Returns:
        String representation of the number in the target base
        
    Raises:
        ValueError: If bases are out of range or number is invalid
    """
    if not isinstance(from_base, int) or not isinstance(to_base, int):
        raise TypeError("Bases must be integers")
    
    if from_base < 2 or from_base > 36:
        raise ValueError(f"from_base must be between 2 and 36, got {from_base}")
    
    if to_base < 2 or to_base > 36:
        raise ValueError(f"to_base must be between 2 and 36, got {to_base}")
    
    # Convert to string if needed
    number_str = str(number)
    
    # Handle negative numbers
    negative = False
    if number_str.startswith('-'):
        negative = True
        number_str = number_str[1:]
    
    # Convert from source base to decimal
    try:
        decimal_value = int(number_str, from_base)
    except ValueError as e:
        raise ValueError(f"Invalid number '{number_str}' for base {from_base}") from e
    
    # Handle zero
    if decimal_value == 0:
        return '0'
    
    # Convert from decimal to target base
    digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    result = ''
    
    while decimal_value > 0:
        result = digits[decimal_value % to_base] + result
        decimal_value //= to_base
    
    return ('-' + result) if negative else result
