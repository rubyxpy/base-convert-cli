#!/usr/bin/env python3
"""Validation utilities for base conversion operations."""

from typing import Tuple


def validate_base(base: int, name: str = "Base") -> None:
    """Validate that a base is within acceptable range (2-36).
    
    Args:
        base: The base number to validate
        name: Name of the base for error messages (default: "Base")
        
    Raises:
        ValueError: If base is not between 2 and 36
        TypeError: If base is not an integer
    """
    if not isinstance(base, int):
        raise TypeError(f"{name} must be an integer, got {type(base).__name__}")
    if base < 2 or base > 36:
        raise ValueError(f"{name} must be between 2 and 36, got {base}")


def validate_number_for_base(number: str, base: int) -> None:
    """Validate that a number string is valid for the given base.
    
    Args:
        number: The number string to validate
        base: The base to validate against
        
    Raises:
        ValueError: If the number contains invalid digits for the base
        TypeError: If number is not a string
    """
    if not isinstance(number, str):
        raise TypeError(f"Number must be a string, got {type(number).__name__}")
    
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    valid_digits = set(digits[:base])
    number_clean = number.lower().strip()
    
    if not number_clean:
        raise ValueError("Number string cannot be empty")
    
    for digit in number_clean:
        if digit not in valid_digits:
            raise ValueError(
                f"Invalid digit '{digit}' for base {base}. "
                f"Valid digits: {digits[:base]}"
            )


def validate_conversion(number: str, from_base: int, to_base: int) -> Tuple[str, int, int]:
    """Validate all parameters for a base conversion operation.
    
    Args:
        number: The number string to convert
        from_base: The source base
        to_base: The target base
        
    Returns:
        Tuple of (cleaned_number, from_base, to_base)
        
    Raises:
        ValueError: If any parameter is invalid
        TypeError: If parameters are of wrong type
    """
    validate_base(from_base, "Source base")
    validate_base(to_base, "Target base")
    validate_number_for_base(number, from_base)
    
    return number.lower().strip(), from_base, to_base


def is_valid_digit(digit: str, base: int) -> bool:
    """Check if a digit is valid for a given base.
    
    Args:
        digit: Single character to check
        base: The base to check against
        
    Returns:
        True if digit is valid for the base, False otherwise
    """
    if not isinstance(digit, str) or len(digit) != 1:
        return False
    
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    return digit.lower() in digits[:base]


if __name__ == "__main__":
    # Simple self-test
    print("Running validation tests...")
    
    try:
        validate_base(10)
        print("✓ Valid base 10")
    except ValueError as e:
        print(f"✗ {e}")
    
    try:
        validate_base(1)
        print("✗ Should have rejected base 1")
    except ValueError:
        print("✓ Correctly rejected base 1")
    
    try:
        validate_number_for_base("123", 10)
        print("✓ Valid decimal number")
    except ValueError as e:
        print(f"✗ {e}")
    
    try:
        validate_number_for_base("abc", 10)
        print("✗ Should have rejected 'abc' for base 10")
    except ValueError:
        print("✓ Correctly rejected invalid digit")
    
    print("\nChecking individual digits:")
    print(f"'5' valid for base 10: {is_valid_digit('5', 10)}")
    print(f"'a' valid for base 10: {is_valid_digit('a', 10)}")
    print(f"'f' valid for base 16: {is_valid_digit('f', 16)}")
    
    print("\nAll tests completed!")
