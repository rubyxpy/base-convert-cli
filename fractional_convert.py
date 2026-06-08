#!/usr/bin/env python3
"""Fractional base conversion utility.

Provides functionality to convert numbers with fractional parts between different bases.
"""

import sys
from typing import Tuple


def convert_integer_part(num: int, to_base: int) -> str:
    """Convert integer part to target base.
    
    Args:
        num: Integer to convert
        to_base: Target base (2-36)
        
    Returns:
        String representation in target base
    """
    if num == 0:
        return '0'
    
    digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    result = []
    
    while num > 0:
        result.append(digits[num % to_base])
        num //= to_base
    
    return ''.join(reversed(result))


def convert_fractional_part(fraction: float, to_base: int, precision: int = 10) -> str:
    """Convert fractional part to target base.
    
    Args:
        fraction: Fractional part (0.0 to 1.0)
        to_base: Target base (2-36)
        precision: Maximum number of fractional digits
        
    Returns:
        String representation of fractional part in target base
    """
    if fraction == 0:
        return ''
    
    digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    result = []
    seen = {}
    
    for i in range(precision):
        if fraction == 0:
            break
        
        # Check for repeating pattern
        if fraction in seen:
            break
        seen[fraction] = i
        
        fraction *= to_base
        digit = int(fraction)
        result.append(digits[digit])
        fraction -= digit
    
    return ''.join(result)


def parse_number(num_str: str, from_base: int) -> Tuple[int, float]:
    """Parse a number string in given base into integer and fractional parts.
    
    Args:
        num_str: Number string (may contain decimal point)
        from_base: Source base (2-36)
        
    Returns:
        Tuple of (integer_part, fractional_part) in base 10
    """
    digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    num_str = num_str.upper().strip()
    
    if '.' in num_str:
        int_part_str, frac_part_str = num_str.split('.')
    else:
        int_part_str = num_str
        frac_part_str = ''
    
    # Convert integer part
    int_value = 0
    if int_part_str:
        for char in int_part_str:
            int_value = int_value * from_base + digits.index(char)
    
    # Convert fractional part
    frac_value = 0.0
    if frac_part_str:
        for i, char in enumerate(frac_part_str):
            frac_value += digits.index(char) * (from_base ** -(i + 1))
    
    return int_value, frac_value


def convert_fractional(num_str: str, from_base: int, to_base: int, precision: int = 10) -> str:
    """Convert a number with fractional part between bases.
    
    Args:
        num_str: Number string in source base
        from_base: Source base (2-36)
        to_base: Target base (2-36)
        precision: Maximum fractional digits in result
        
    Returns:
        Number string in target base
        
    Raises:
        ValueError: If bases are invalid or number format is wrong
    """
    if not (2 <= from_base <= 36 and 2 <= to_base <= 36):
        raise ValueError('Bases must be between 2 and 36')
    
    # Parse the number
    int_part, frac_part = parse_number(num_str, from_base)
    
    # Convert both parts
    result_int = convert_integer_part(int_part, to_base)
    result_frac = convert_fractional_part(frac_part, to_base, precision)
    
    if result_frac:
        return f"{result_int}.{result_frac}"
    return result_int


def main():
    """CLI entry point for fractional base conversion."""
    if len(sys.argv) < 4:
        print("Usage: fractional_convert.py <number> <from_base> <to_base> [precision]")
        print("Example: fractional_convert.py 10.5 10 2")
        sys.exit(1)
    
    num_str = sys.argv[1]
    from_base = int(sys.argv[2])
    to_base = int(sys.argv[3])
    precision = int(sys.argv[4]) if len(sys.argv) > 4 else 10
    
    try:
        result = convert_fractional(num_str, from_base, to_base, precision)
        print(result)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
