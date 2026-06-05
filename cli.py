"""Base conversion CLI tool."""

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
    decimal_value = int(number, from_base)
    
    # Convert to target base
    if to_base == 10:
        return str(decimal_value)
    
    if decimal_value == 0:
        return "0"
    
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    result = []
    
    while decimal_value > 0:
        result.append(digits[decimal_value % to_base])
        decimal_value //= to_base
    
    return ''.join(reversed(result))


def main() -> Optional[int]:
    """Main entry point for the CLI.
    
    Returns:
        Exit code (0 for success, 1 for error)
    """
    if len(sys.argv) != 4:
        print("Usage: python cli.py <number> <from_base> <to_base>")
        return 1
    
    number = sys.argv[1]
    try:
        from_base = int(sys.argv[2])
        to_base = int(sys.argv[3])
    except ValueError:
        print("Error: Bases must be integers")
        return 1
    
    try:
        result = convert_base(number, from_base, to_base)
        print(result)
        return 0
    except ValueError as e:
        print(f"Error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main() or 0)
