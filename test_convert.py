"""Unit tests for base conversion functionality in cli.py."""

import pytest
from cli import convert_base


class TestConvertBase:
    """Test suite for the convert_base function."""

    def test_decimal_to_binary(self):
        """Test conversion from decimal to binary."""
        assert convert_base("10", 10, 2) == "1010"
        assert convert_base("255", 10, 2) == "11111111"
        assert convert_base("0", 10, 2) == "0"

    def test_decimal_to_hexadecimal(self):
        """Test conversion from decimal to hexadecimal."""
        assert convert_base("255", 10, 16) == "FF"
        assert convert_base("16", 10, 16) == "10"
        assert convert_base("2748", 10, 16) == "ABC"

    def test_binary_to_decimal(self):
        """Test conversion from binary to decimal."""
        assert convert_base("1010", 2, 10) == "10"
        assert convert_base("11111111", 2, 10) == "255"
        assert convert_base("0", 2, 10) == "0"

    def test_hexadecimal_to_decimal(self):
        """Test conversion from hexadecimal to decimal."""
        assert convert_base("FF", 16, 10) == "255"
        assert convert_base("10", 16, 10) == "16"
        assert convert_base("ABC", 16, 10) == "2748"

    def test_binary_to_hexadecimal(self):
        """Test conversion from binary to hexadecimal."""
        assert convert_base("11111111", 2, 16) == "FF"
        assert convert_base("1010", 2, 16) == "A"

    def test_hexadecimal_to_binary(self):
        """Test conversion from hexadecimal to binary."""
        assert convert_base("FF", 16, 2) == "11111111"
        assert convert_base("A", 16, 2) == "1010"

    def test_octal_conversions(self):
        """Test conversions involving octal base."""
        assert convert_base("10", 10, 8) == "12"
        assert convert_base("12", 8, 10) == "10"
        assert convert_base("777", 8, 10) == "511"

    def test_same_base_conversion(self):
        """Test conversion when from_base equals to_base."""
        assert convert_base("123", 10, 10) == "123"
        assert convert_base("ABC", 16, 16) == "ABC"

    def test_zero_conversion(self):
        """Test conversion of zero across different bases."""
        assert convert_base("0", 10, 2) == "0"
        assert convert_base("0", 2, 10) == "0"
        assert convert_base("0", 16, 8) == "0"

    def test_case_insensitive_input(self):
        """Test that hexadecimal input is case-insensitive."""
        assert convert_base("abc", 16, 10) == "2748"
        assert convert_base("ABC", 16, 10) == "2748"
        assert convert_base("AbC", 16, 10) == "2748"

    def test_large_numbers(self):
        """Test conversion of large numbers."""
        assert convert_base("1000000", 10, 2) == "11110100001001000000"
        assert convert_base("FFFFFFFF", 16, 10) == "4294967295"

    def test_base_36_conversions(self):
        """Test conversions with base 36 (maximum supported base)."""
        assert convert_base("Z", 36, 10) == "35"
        assert convert_base("10", 36, 10) == "36"
        assert convert_base("35", 10, 36) == "Z"

    def test_invalid_digit_for_base(self):
        """Test that invalid digits for a given base raise ValueError."""
        with pytest.raises(ValueError):
            convert_base("2", 2, 10)  # '2' is invalid in binary
        with pytest.raises(ValueError):
            convert_base("G", 16, 10)  # 'G' is invalid in hexadecimal

    def test_empty_string(self):
        """Test that empty string input raises ValueError."""
        with pytest.raises(ValueError):
            convert_base("", 10, 2)

    def test_invalid_characters(self):
        """Test that invalid characters raise ValueError."""
        with pytest.raises(ValueError):
            convert_base("12@34", 10, 16)
        with pytest.raises(ValueError):
            convert_base("1 2 3", 10, 8)
