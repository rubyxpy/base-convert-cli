"""Comprehensive test suite for core base conversion module."""

import unittest
from convert_base import convert_base


class TestConvertBase(unittest.TestCase):
    """Test cases for basic base conversion functionality."""

    def test_decimal_to_binary(self):
        """Test conversion from decimal to binary."""
        self.assertEqual(convert_base("10", 10, 2), "1010")
        self.assertEqual(convert_base("255", 10, 2), "11111111")
        self.assertEqual(convert_base("1", 10, 2), "1")

    def test_decimal_to_hexadecimal(self):
        """Test conversion from decimal to hexadecimal."""
        self.assertEqual(convert_base("255", 10, 16), "FF")
        self.assertEqual(convert_base("16", 10, 16), "10")
        self.assertEqual(convert_base("4095", 10, 16), "FFF")

    def test_binary_to_decimal(self):
        """Test conversion from binary to decimal."""
        self.assertEqual(convert_base("1010", 2, 10), "10")
        self.assertEqual(convert_base("11111111", 2, 10), "255")
        self.assertEqual(convert_base("1", 2, 10), "1")

    def test_hexadecimal_to_decimal(self):
        """Test conversion from hexadecimal to decimal."""
        self.assertEqual(convert_base("FF", 16, 10), "255")
        self.assertEqual(convert_base("10", 16, 10), "16")
        self.assertEqual(convert_base("FFF", 16, 10), "4095")

    def test_binary_to_hexadecimal(self):
        """Test conversion from binary to hexadecimal."""
        self.assertEqual(convert_base("11111111", 2, 16), "FF")
        self.assertEqual(convert_base("1010", 2, 16), "A")
        self.assertEqual(convert_base("10000", 2, 16), "10")

    def test_hexadecimal_to_binary(self):
        """Test conversion from hexadecimal to binary."""
        self.assertEqual(convert_base("FF", 16, 2), "11111111")
        self.assertEqual(convert_base("A", 16, 2), "1010")
        self.assertEqual(convert_base("10", 16, 2), "10000")

    def test_octal_conversions(self):
        """Test conversions involving octal base."""
        self.assertEqual(convert_base("10", 10, 8), "12")
        self.assertEqual(convert_base("12", 8, 10), "10")
        self.assertEqual(convert_base("777", 8, 10), "511")

    def test_zero(self):
        """Test conversion of zero."""
        self.assertEqual(convert_base("0", 10, 2), "0")
        self.assertEqual(convert_base("0", 2, 10), "0")
        self.assertEqual(convert_base("0", 16, 10), "0")

    def test_large_numbers(self):
        """Test conversion of large numbers."""
        self.assertEqual(convert_base("1000000", 10, 16), "F4240")
        self.assertEqual(convert_base("F4240", 16, 10), "1000000")

    def test_same_base(self):
        """Test conversion when source and target bases are the same."""
        self.assertEqual(convert_base("123", 10, 10), "123")
        self.assertEqual(convert_base("FF", 16, 16), "FF")
        self.assertEqual(convert_base("1010", 2, 2), "1010")

    def test_base_36(self):
        """Test conversions with base 36 (maximum standard base)."""
        self.assertEqual(convert_base("Z", 36, 10), "35")
        self.assertEqual(convert_base("35", 10, 36), "Z")
        self.assertEqual(convert_base("10", 36, 10), "36")

    def test_case_insensitive_input(self):
        """Test that input is case-insensitive for letters."""
        self.assertEqual(convert_base("ff", 16, 10), "255")
        self.assertEqual(convert_base("FF", 16, 10), "255")
        self.assertEqual(convert_base("Ff", 16, 10), "255")

    def test_various_bases(self):
        """Test conversions between various uncommon bases."""
        self.assertEqual(convert_base("100", 3, 10), "9")
        self.assertEqual(convert_base("9", 10, 3), "100")
        self.assertEqual(convert_base("44", 5, 7), "23")


if __name__ == "__main__":
    unittest.main()
