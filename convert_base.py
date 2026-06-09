"""Base conversion utility for converting numbers between different bases."""


def convert_base(number: str, from_base: int, to_base: int) -> str:
    """Convert a number from one base to another.
    
    Args:
        number: The number to convert as a string
        from_base: The base to convert from (2-36)
        to_base: The base to convert to (2-36)
        
    Returns:
        The converted number as a string
        
    Raises:
        ValueError: If bases are invalid or number contains invalid digits
    """
    if from_base < 2 or from_base > 36:
        raise ValueError(f"from_base must be between 2 and 36, got {from_base}")
    
    if to_base < 2 or to_base > 36:
        raise ValueError(f"to_base must be between 2 and 36, got {to_base}")
    
    # Handle empty string
    if not number:
        raise ValueError("Number cannot be empty")
    
    # Convert from source base to decimal
    try:
        decimal_value = int(number, from_base)
    except ValueError as e:
        raise ValueError(f"Invalid number '{number}' for base {from_base}") from e
    
    # Handle zero
    if decimal_value == 0:
        return "0"
    
    # Handle negative numbers
    negative = decimal_value < 0
    if negative:
        decimal_value = abs(decimal_value)
    
    # Convert from decimal to target base
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = []
    
    while decimal_value > 0:
        remainder = decimal_value % to_base
        result.append(digits[remainder])
        decimal_value //= to_base
    
    result.reverse()
    result_str = "".join(result)
    
    return f"-{result_str}" if negative else result_str


if __name__ == "__main__":
    # Example usage
    print(convert_base("1010", 2, 10))  # Binary to decimal: 10
    print(convert_base("FF", 16, 10))   # Hex to decimal: 255
    print(convert_base("255", 10, 16))  # Decimal to hex: FF
    print(convert_base("10", 10, 2))    # Decimal to binary: 1010
