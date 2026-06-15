"""Base conversion module with type hints."""
from typing import Union


def convert_base(
    number: Union[int, str],
    from_base: int,
    to_base: int
) -> str:
    """Convert a number from one base to another.
    
    Args:
        number: The number to convert (as string or int)
        from_base: The base to convert from (2-36)
        to_base: The base to convert to (2-36)
        
    Returns:
        The converted number as a string
        
    Raises:
        ValueError: If bases are invalid or number contains invalid digits
    """
    if not isinstance(from_base, int) or not isinstance(to_base, int):
        raise TypeError("Bases must be integers")
    
    if from_base < 2 or from_base > 36:
        raise ValueError(f"from_base must be between 2 and 36, got {from_base}")
    
    if to_base < 2 or to_base > 36:
        raise ValueError(f"to_base must be between 2 and 36, got {to_base}")
    
    # Convert to string if integer
    number_str = str(number)
    
    # Handle empty string
    if not number_str:
        raise ValueError("Number cannot be empty")
    
    # Convert from source base to decimal (base 10)
    decimal_value = int(number_str, from_base)
    
    # Handle zero case
    if decimal_value == 0:
        return "0"
    
    # Convert from decimal to target base
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = []
    
    while decimal_value > 0:
        remainder = decimal_value % to_base
        result.append(digits[remainder])
        decimal_value //= to_base
    
    return ''.join(reversed(result))


def convert_base_with_validation(
    number: str,
    from_base: int,
    to_base: int
) -> str:
    """Convert a number with additional validation.
    
    Args:
        number: The number to convert as a string
        from_base: The base to convert from (2-36)
        to_base: The base to convert to (2-36)
        
    Returns:
        The converted number as a string
        
    Raises:
        ValueError: If input is invalid
    """
    if not number:
        raise ValueError("Number cannot be empty")
    
    # Validate that all digits are valid for the source base
    valid_digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"[:from_base]
    for digit in number.upper():
        if digit not in valid_digits:
            raise ValueError(
                f"Digit '{digit}' is not valid for base {from_base}"
            )
    
    return convert_base(number, from_base, to_base)
