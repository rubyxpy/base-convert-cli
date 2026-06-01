#!/usr/bin/env python3
import pytest
from cli import convert_base


def test_convert_base_decimal_to_binary():
    """Test converting decimal to binary."""
    assert convert_base("10", 10, 2) == "1010"
    assert convert_base("255", 10, 2) == "11111111"
    assert convert_base("0", 10, 2) == "0"


def test_convert_base_binary_to_decimal():
    """Test converting binary to decimal."""
    assert convert_base("1010", 2, 10) == "10"
    assert convert_base("11111111", 2, 10) == "255"
    assert convert_base("0", 2, 10) == "0"


def test_convert_base_decimal_to_hexadecimal():
    """Test converting decimal to hexadecimal."""
    assert convert_base("255", 10, 16) == "ff"
    assert convert_base("16", 10, 16) == "10"
    assert convert_base("31", 10, 16) == "1f"


def test_convert_base_hexadecimal_to_decimal():
    """Test converting hexadecimal to decimal."""
    assert convert_base("ff", 16, 10) == "255"
    assert convert_base("10", 16, 10) == "16"
    assert convert_base("1f", 16, 10) == "31"


def test_convert_base_hexadecimal_to_binary():
    """Test converting hexadecimal to binary."""
    assert convert_base("ff", 16, 2) == "11111111"
    assert convert_base("a", 16, 2) == "1010"


def test_convert_base_case_insensitive():
    """Test that input is case insensitive."""
    assert convert_base("FF", 16, 10) == "255"
    assert convert_base("Ff", 16, 10) == "255"
    assert convert_base("fF", 16, 10) == "255"


def test_convert_base_whitespace_handling():
    """Test that whitespace is properly stripped."""
    assert convert_base(" ff ", 16, 10) == "255"
    assert convert_base("\t10\n", 10, 2) == "1010"


def test_convert_base_octal():
    """Test octal conversions."""
    assert convert_base("10", 8, 10) == "8"
    assert convert_base("77", 8, 10) == "63"
    assert convert_base("8", 10, 8) == "10"


def test_convert_base_base_36():
    """Test base 36 conversions."""
    assert convert_base("z", 36, 10) == "35"
    assert convert_base("10", 36, 10) == "36"
    assert convert_base("35", 10, 36) == "z"


def test_convert_base_invalid_base():
    """Test that invalid bases raise ValueError."""
    with pytest.raises(ValueError, match="Base must be between 2 and 36"):
        convert_base("10", 1, 10)
    with pytest.raises(ValueError, match="Base must be between 2 and 36"):
        convert_base("10", 10, 37)
    with pytest.raises(ValueError, match="Base must be between 2 and 36"):
        convert_base("10", 0, 10)


def test_convert_base_invalid_digit():
    """Test that invalid digits raise ValueError."""
    with pytest.raises(ValueError, match="Invalid digit '2' for base 2"):
        convert_base("102", 2, 10)
    with pytest.raises(ValueError, match="Invalid digit 'g' for base 16"):
        convert_base("fg", 16, 10)
    with pytest.raises(ValueError, match="Invalid digit 'a' for base 10"):
        convert_base("1a0", 10, 2)


def test_convert_base_zero():
    """Test that zero converts correctly in all bases."""
    assert convert_base("0", 2, 10) == "0"
    assert convert_base("0", 10, 16) == "0"
    assert convert_base("0", 36, 2) == "0"


def test_convert_base_large_numbers():
    """Test converting large numbers."""
    assert convert_base("1000", 10, 2) == "1111101000"
    assert convert_base("1111101000", 2, 10) == "1000"
    assert convert_base("3e8", 16, 10) == "1000"
