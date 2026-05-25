#!/usr/bin/env python3
import sys
import argparse

def convert_base(number, from_base, to_base):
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

def main():
    parser = argparse.ArgumentParser(
        description="Convert numbers between different bases",
        epilog="Examples: %(prog)s 255 -f 10 -t 16  # decimal to hex\n"
               "          %(prog)s ff -f 16 -t 2   # hex to binary"
    )
    parser.add_argument("number", help="Number to convert")
    parser.add_argument("-f", "--from-base", type=int, default=10,
                        help="Source base (2-36, default: 10)")
    parser.add_argument("-t", "--to-base", type=int, default=16,
                        help="Target base (2-36, default: 16)")
    parser.add_argument("-b", "--binary", action="store_true",
                        help="Convert to binary (shortcut for -t 2)")
    parser.add_argument("-o", "--octal", action="store_true",
                        help="Convert to octal (shortcut for -t 8)")
    parser.add_argument("-x", "--hex", action="store_true",
                        help="Convert to hexadecimal (shortcut for -t 16)")
    
    args = parser.parse_args()
    
    # Handle shortcuts
    if args.binary:
        args.to_base = 2
    elif args.octal:
        args.to_base = 8
    elif args.hex:
        args.to_base = 16
    
    try:
        result = convert_base(args.number, args.from_base, args.to_base)
        print(result)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()