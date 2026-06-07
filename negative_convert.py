"""Module for handling negative number base conversions.

This module provides functionality to convert negative numbers between different bases,
addressing issue #14 by properly handling the sign during conversion.
"""

from convert_base import convert_base


def convert_negative(number_str, from_base, to_base):
    """Convert a number (including negatives) from one base to another.
    
    Args:
        number_str: String representation of the number (may include '-' prefix)
        from_base: Source base (2-36)
        to_base: Target base (2-36)
        
    Returns:
        String representation of the converted number with sign preserved
        
    Raises:
        ValueError: If bases are invalid or number format is incorrect
    """
    if not isinstance(number_str, str):
        raise ValueError("Input must be a string")
    
    if not (2 <= from_base <= 36 and 2 <= to_base <= 36):
        raise ValueError("Bases must be between 2 and 36")
    
    number_str = number_str.strip()
    
    if not number_str:
        raise ValueError("Input cannot be empty")
    
    # Check if number is negative
    is_negative = number_str.startswith('-')
    
    if is_negative:
        # Remove the negative sign for conversion
        number_str = number_str[1:]
        
        if not number_str:
            raise ValueError("Invalid number format: '-' without digits")
    
    # Convert the absolute value
    result = convert_base(number_str, from_base, to_base)
    
    # Add back the negative sign if needed
    if is_negative:
        result = '-' + result
    
    return result


def is_valid_negative_number(number_str, base):
    """Check if a string represents a valid number in the given base (including negatives).
    
    Args:
        number_str: String to validate
        base: Base to check against (2-36)
        
    Returns:
        Boolean indicating if the string is valid
    """
    if not isinstance(number_str, str) or not number_str:
        return False
    
    if not (2 <= base <= 36):
        return False
    
    number_str = number_str.strip()
    
    # Handle negative sign
    if number_str.startswith('-'):
        number_str = number_str[1:]
        if not number_str:
            return False
    
    # Valid digits for the base
    valid_digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'[:base]
    
    # Check each character
    for char in number_str.upper():
        if char not in valid_digits:
            return False
    
    return True
