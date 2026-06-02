"""Base conversion CLI tool."""

import sys
from typing import Optional


def convert_base(number: str, from_base: int, to_base: int) -> str:
    """Convert a number from one base to another.
    
    Args:
        number: The number to convert as a string
        from_base: The base of the input number (2-36)
        to_base: The base to convert to (2-36)
        
    Returns:
        The converted number as a string
        
    Raises:
        ValueError: If bases are invalid or number cannot be converted
    """
    if from_base < 2 or from_base > 36:
        raise ValueError(f"from_base must be between 2 and 36, got {from_base}")
    if to_base < 2 or to_base > 36:
        raise ValueError(f"to_base must be between 2 and 36, got {to_base}")
    
    # Convert to decimal first
    try:
        decimal_value = int(number, from_base)
    except ValueError as e:
        raise ValueError(f"Cannot convert '{number}' from base {from_base}: {e}")
    
    # Convert from decimal to target base
    if decimal_value == 0:
        return "0"
    
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""
    negative = decimal_value < 0
    decimal_value = abs(decimal_value)
    
    while decimal_value > 0:
        result = digits[decimal_value % to_base] + result
        decimal_value //= to_base
    
    return ("-" + result) if negative else result


def parse_args(args: list[str]) -> Optional[tuple[str, int, int]]:
    """Parse command line arguments.
    
    Args:
        args: Command line arguments (excluding script name)
        
    Returns:
        Tuple of (number, from_base, to_base) or None if invalid
    """
    if len(args) != 3:
        return None
    
    try:
        number = args[0]
        from_base = int(args[1])
        to_base = int(args[2])
        return (number, from_base, to_base)
    except ValueError:
        return None


def main() -> None:
    """Main entry point for the CLI."""
    if len(sys.argv) != 4:
        print("Usage: python cli.py <number> <from_base> <to_base>")
        print("Example: python cli.py 1010 2 10")
        sys.exit(1)
    
    parsed = parse_args(sys.argv[1:])
    if parsed is None:
        print("Error: Invalid arguments")
        print("Bases must be integers between 2 and 36")
        sys.exit(1)
    
    number, from_base, to_base = parsed
    
    try:
        result = convert_base(number, from_base, to_base)
        print(f"{number} (base {from_base}) = {result} (base {to_base})")
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
