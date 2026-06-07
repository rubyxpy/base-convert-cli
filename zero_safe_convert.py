#!/usr/bin/env python3
"""Zero-safe base conversion wrapper.

Handles edge case where input is zero, which causes issues in some base conversion implementations.
"""

import sys
from typing import Optional


def convert_with_zero_handling(number: str, from_base: int, to_base: int) -> str:
    """Convert a number between bases with proper zero handling.
    
    Args:
        number: The number to convert as a string
        from_base: The base of the input number (2-36)
        to_base: The base to convert to (2-36)
        
    Returns:
        The converted number as a string
        
    Raises:
        ValueError: If bases are out of range or number is invalid
    """
    if not (2 <= from_base <= 36 and 2 <= to_base <= 36):
        raise ValueError(f"Bases must be between 2 and 36, got from_base={from_base}, to_base={to_base}")
    
    # Clean the input
    number = number.strip()
    
    # Handle empty string
    if not number:
        raise ValueError("Cannot convert empty string")
    
    # Handle zero specially - it's the same in all bases
    if number == '0' or number == '-0' or number == '+0':
        return '0'
    
    # Handle negative numbers
    is_negative = False
    if number.startswith('-'):
        is_negative = True
        number = number[1:]
    elif number.startswith('+'):
        number = number[1:]
    
    # Validate the input contains only valid digits for the source base
    valid_digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'[:from_base]
    for char in number.upper():
        if char not in valid_digits:
            raise ValueError(f"Invalid digit '{char}' for base {from_base}")
    
    # Convert to base 10 first
    decimal_value = int(number, from_base)
    
    # Handle zero that might result from conversion
    if decimal_value == 0:
        return '0'
    
    # Convert from base 10 to target base
    if to_base == 10:
        result = str(decimal_value)
    else:
        digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        result = ''
        temp = decimal_value
        while temp > 0:
            result = digits[temp % to_base] + result
            temp //= to_base
    
    # Add negative sign if needed
    if is_negative:
        result = '-' + result
    
    return result


def main():
    """CLI interface for zero-safe base conversion."""
    if len(sys.argv) != 4:
        print("Usage: python zero_safe_convert.py <number> <from_base> <to_base>")
        print("Example: python zero_safe_convert.py 0 10 2")
        sys.exit(1)
    
    number = sys.argv[1]
    try:
        from_base = int(sys.argv[2])
        to_base = int(sys.argv[3])
    except ValueError:
        print("Error: Bases must be integers")
        sys.exit(1)
    
    try:
        result = convert_with_zero_handling(number, from_base, to_base)
        print(f"{number} (base {from_base}) = {result} (base {to_base})")
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
