import pytest
from convert_base import convert_base


class TestConvertBase:
    """Test suite for core base conversion functionality."""

    def test_decimal_to_binary(self):
        """Test conversion from decimal to binary."""
        assert convert_base(10, 10, 2) == "1010"
        assert convert_base(255, 10, 2) == "11111111"
        assert convert_base(1, 10, 2) == "1"

    def test_decimal_to_hexadecimal(self):
        """Test conversion from decimal to hexadecimal."""
        assert convert_base(255, 10, 16) == "FF"
        assert convert_base(16, 10, 16) == "10"
        assert convert_base(4095, 10, 16) == "FFF"

    def test_binary_to_decimal(self):
        """Test conversion from binary to decimal."""
        assert convert_base("1010", 2, 10) == "10"
        assert convert_base("11111111", 2, 10) == "255"
        assert convert_base("1", 2, 10) == "1"

    def test_hexadecimal_to_decimal(self):
        """Test conversion from hexadecimal to decimal."""
        assert convert_base("FF", 16, 10) == "255"
        assert convert_base("10", 16, 10) == "16"
        assert convert_base("A", 16, 10) == "10"

    def test_binary_to_hexadecimal(self):
        """Test conversion from binary to hexadecimal."""
        assert convert_base("1010", 2, 16) == "A"
        assert convert_base("11111111", 2, 16) == "FF"
        assert convert_base("1111", 2, 16) == "F"

    def test_octal_conversions(self):
        """Test conversions involving octal base."""
        assert convert_base("77", 8, 10) == "63"
        assert convert_base(63, 10, 8) == "77"
        assert convert_base("100", 8, 2) == "1000000"

    def test_base_36_conversions(self):
        """Test conversions with maximum base (36)."""
        assert convert_base("Z", 36, 10) == "35"
        assert convert_base(35, 10, 36) == "Z"
        assert convert_base("10", 36, 10) == "36"

    def test_same_base_conversion(self):
        """Test conversion when from_base equals to_base."""
        assert convert_base("123", 10, 10) == "123"
        assert convert_base("FF", 16, 16) == "FF"
        assert convert_base("1010", 2, 2) == "1010"

    def test_zero_conversion(self):
        """Test conversion of zero in various bases."""
        assert convert_base(0, 10, 2) == "0"
        assert convert_base("0", 2, 16) == "0"
        assert convert_base("0", 16, 10) == "0"

    def test_large_numbers(self):
        """Test conversion of large numbers."""
        assert convert_base(1000000, 10, 16) == "F4240"
        assert convert_base("F4240", 16, 10) == "1000000"
        assert convert_base(1024, 10, 2) == "10000000000"

    def test_case_insensitive_input(self):
        """Test that hexadecimal input is case insensitive."""
        assert convert_base("ff", 16, 10) == "255"
        assert convert_base("FF", 16, 10) == "255"
        assert convert_base("Ff", 16, 10) == "255"

    def test_arbitrary_base_conversions(self):
        """Test conversions between arbitrary bases."""
        assert convert_base("123", 5, 7) == "41"
        assert convert_base("321", 4, 9) == "62"
        assert convert_base("100", 3, 5) == "14"

    def test_single_digit_conversions(self):
        """Test conversion of single digit numbers."""
        assert convert_base("1", 2, 10) == "1"
        assert convert_base("9", 10, 16) == "9"
        assert convert_base("7", 8, 2) == "111"

    def test_base_range_limits(self):
        """Test conversions at base boundaries (2 and 36)."""
        assert convert_base("10", 2, 36) == "2"
        assert convert_base("ZZ", 36, 2) == "110010001"
