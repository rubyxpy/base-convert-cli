#!/usr/bin/env python3
"""Command-line interface for base conversion utility."""

import sys
from typing import Optional


def convert_base(number: str, from_base: int, to_base: int) -> str:
    """Convert a number from one base to another.
    
    Args:
        number: The number to convert as a string
        from_base: The base to convert from (2-36)
        to_base: The base to convert to (2-36)
        
    Returns:
        The converted number as a string
        
    Raises:
        ValueError: If bases are invalid or number is invalid for the given base
    """
    if from_base < 2 or from_base > 36:
        raise ValueError(f"from_base must be between 2 and 36, got {from_base}")
    if to_base < 2 or to_base > 36:
        raise ValueError(f"to_base must be between 2 and 36, got {to_base}")
    
    # Convert to decimal first
    try:
        decimal_value = int(number, from_base)
    except ValueError:
        raise ValueError(f"Invalid number '{number}' for base {from_base}")
    
    # Convert from decimal to target base
    if decimal_value == 0:
        return "0"
    
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""
    
    while decimal_value > 0:
        result = digits[decimal_value % to_base] + result
        decimal_value //= to_base
    
    return result


def parse_args(args: list[str]) -> tuple[str, int, int]:
    """Parse command-line arguments.
    
    Args:
        args: List of command-line arguments
        
    Returns:
        Tuple of (number, from_base, to_base)
        
    Raises:
        ValueError: If arguments are invalid
    """
    if len(args) != 3:
        raise ValueError("Usage: cli.py <number> <from_base> <to_base>")
    
    number = args[0]
    try:
        from_base = int(args[1])
        to_base = int(args[2])
    except ValueError:
        raise ValueError("Bases must be integers")
    
    return number, from_base, to_base


def main() -> Optional[int]:
    """Main entry point for the CLI application.
    
    Returns:
        Exit code (0 for success, 1 for error) or None
    """
    try:
        if len(sys.argv) < 2:
            print("Usage: cli.py <number> <from_base> <to_base>")
            print("Example: cli.py 1010 2 10")
            return 1
        
        number, from_base, to_base = parse_args(sys.argv[1:])
        result = convert_base(number, from_base, to_base)
        print(result)
        return 0
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main() or 0)
