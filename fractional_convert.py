#!/usr/bin/env python3
"""Fractional base conversion utility.

Converts numbers with fractional parts between different bases.
Handles both integer and fractional components separately.
"""

import sys


def convert_integer_part(num: int, to_base: int) -> str:
    """Convert integer part to target base."""
    if num == 0:
        return '0'
    
    digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    result = []
    
    while num > 0:
        result.append(digits[num % to_base])
        num //= to_base
    
    return ''.join(reversed(result))


def convert_fractional_part(frac: float, to_base: int, precision: int = 10) -> str:
    """Convert fractional part to target base."""
    if frac == 0:
        return '0'
    
    digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    result = []
    
    for _ in range(precision):
        frac *= to_base
        digit = int(frac)
        result.append(digits[digit])
        frac -= digit
        
        if frac == 0:
            break
    
    return ''.join(result).rstrip('0') or '0'


def parse_number(num_str: str, from_base: int) -> tuple[int, float]:
    """Parse a number string in given base to integer and fractional parts."""
    parts = num_str.upper().split('.')
    
    # Convert integer part
    int_part = 0
    if parts[0]:
        for char in parts[0]:
            digit = int(char, from_base)
            int_part = int_part * from_base + digit
    
    # Convert fractional part
    frac_part = 0.0
    if len(parts) > 1 and parts[1]:
        for i, char in enumerate(parts[1]):
            digit = int(char, from_base)
            frac_part += digit / (from_base ** (i + 1))
    
    return int_part, frac_part


def convert_fractional(num_str: str, from_base: int, to_base: int, precision: int = 10) -> str:
    """Convert a number with fractional part from one base to another.
    
    Args:
        num_str: Number string with optional fractional part (e.g., '10.5', 'A.8')
        from_base: Source base (2-36)
        to_base: Target base (2-36)
        precision: Maximum digits in fractional part (default 10)
    
    Returns:
        Converted number as string
    
    Raises:
        ValueError: If bases are invalid or number format is incorrect
    """
    if not (2 <= from_base <= 36 and 2 <= to_base <= 36):
        raise ValueError('Bases must be between 2 and 36')
    
    if not num_str or num_str.count('.') > 1:
        raise ValueError('Invalid number format')
    
    # Handle negative numbers
    is_negative = num_str.startswith('-')
    if is_negative:
        num_str = num_str[1:]
    
    # Parse number in source base
    int_part, frac_part = parse_number(num_str, from_base)
    
    # Convert to target base
    result_int = convert_integer_part(int_part, to_base)
    result_frac = convert_fractional_part(frac_part, to_base, precision)
    
    # Combine parts
    if result_frac != '0':
        result = f"{result_int}.{result_frac}"
    else:
        result = result_int
    
    return f"-{result}" if is_negative else result


def main():
    """CLI entry point for fractional base conversion."""
    if len(sys.argv) < 4:
        print('Usage: fractional_convert.py <number> <from_base> <to_base> [precision]')
        print('Example: fractional_convert.py 10.5 10 2')
        sys.exit(1)
    
    num_str = sys.argv[1]
    from_base = int(sys.argv[2])
    to_base = int(sys.argv[3])
    precision = int(sys.argv[4]) if len(sys.argv) > 4 else 10
    
    try:
        result = convert_fractional(num_str, from_base, to_base, precision)
        print(result)
    except ValueError as e:
        print(f'Error: {e}', file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
