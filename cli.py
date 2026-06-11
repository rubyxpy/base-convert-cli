#!/usr/bin/env python3
"""Command-line interface for base conversion utilities."""

import sys
from typing import List, Optional, NoReturn


def print_usage() -> None:
    """Print usage information for the CLI."""
    print("Usage: base-convert <number> <from_base> <to_base>")
    print("  number: The number to convert")
    print("  from_base: Source base (2-36)")
    print("  to_base: Target base (2-36)")


def validate_base(base: str, base_name: str) -> int:
    """Validate and convert a base string to integer.
    
    Args:
        base: The base value as a string
        base_name: Name of the base for error messages
    
    Returns:
        The base as an integer
    
    Raises:
        ValueError: If base is invalid
    """
    try:
        base_int = int(base)
    except ValueError:
        raise ValueError(f"{base_name} must be an integer")
    
    if base_int < 2 or base_int > 36:
        raise ValueError(f"{base_name} must be between 2 and 36")
    
    return base_int


def convert_base(number: str, from_base: int, to_base: int) -> str:
    """Convert a number from one base to another.
    
    Args:
        number: The number to convert as a string
        from_base: Source base (2-36)
        to_base: Target base (2-36)
    
    Returns:
        The converted number as a string
    """
    # Convert from source base to decimal
    try:
        decimal_value = int(number, from_base)
    except ValueError:
        raise ValueError(f"Invalid number '{number}' for base {from_base}")
    
    # Handle zero case
    if decimal_value == 0:
        return "0"
    
    # Handle negative numbers
    is_negative = decimal_value < 0
    if is_negative:
        decimal_value = abs(decimal_value)
    
    # Convert from decimal to target base
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    result: List[str] = []
    
    while decimal_value > 0:
        remainder = decimal_value % to_base
        result.append(digits[remainder])
        decimal_value //= to_base
    
    result_str = ''.join(reversed(result))
    
    return f"-{result_str}" if is_negative else result_str


def main(argv: Optional[List[str]] = None) -> int:
    """Main entry point for the CLI.
    
    Args:
        argv: Command-line arguments (defaults to sys.argv)
    
    Returns:
        Exit code (0 for success, 1 for error)
    """
    if argv is None:
        argv = sys.argv
    
    if len(argv) != 4:
        print_usage()
        return 1
    
    number = argv[1]
    from_base_str = argv[2]
    to_base_str = argv[3]
    
    try:
        from_base = validate_base(from_base_str, "from_base")
        to_base = validate_base(to_base_str, "to_base")
        
        result = convert_base(number, from_base, to_base)
        print(result)
        return 0
    
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
