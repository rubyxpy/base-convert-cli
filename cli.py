#!/usr/bin/env python3
import sys
import argparse
from typing import Union

def convert_base(number: Union[str, int], from_base: int, to_base: int) -> str:
    """Convert a number from one base to another."""
    if from_base < 2 or from_base > 36 or to_base < 2 or to_base > 36:
        raise ValueError("Base must be between 2 and 36")
    
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    number = str(number).lower().strip()
    
    # Convert to decimal first
    decimal_value = 0
    for digit in number:
        if digit not in digits[:from_base]:
            raise ValueError(f"Invalid digit '{digit}' for base {from_base}")
        decimal_value = decimal_value * from_base + digits.index(digit)
    
    # Convert from decimal to target base
    if decimal_value == 0:
        return "0"
    
    result = ""
    while decimal_value > 0:
        result = digits[decimal_value % to_base] + result
        decimal_value //= to_base
    
    return result

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert numbers between different bases (2-36)"
    )
    parser.add_argument(
        "number",
        type=str,
        help="The number to convert"
    )
    parser.add_argument(
        "-f", "--from-base",
        type=int,
        default=10,
        help="Source base (default: 10)"
    )
    parser.add_argument(
        "-t", "--to-base",
        type=int,
        default=2,
        help="Target base (default: 2)"
    )
    
    args = parser.parse_args()
    
    try:
        result = convert_base(args.number, args.from_base, args.to_base)
        print(result)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
