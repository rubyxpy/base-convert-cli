import unittest
from unittest.mock import patch
import sys
from cli import convert_base, main


class TestConvertBase(unittest.TestCase):
    """Comprehensive unit tests for convert_base function."""

    def test_decimal_to_binary(self):
        """Test conversion from decimal to binary."""
        self.assertEqual(convert_base("10", 10, 2), "1010")
        self.assertEqual(convert_base("255", 10, 2), "11111111")
        self.assertEqual(convert_base("0", 10, 2), "0")

    def test_binary_to_decimal(self):
        """Test conversion from binary to decimal."""
        self.assertEqual(convert_base("1010", 2, 10), "10")
        self.assertEqual(convert_base("11111111", 2, 10), "255")
        self.assertEqual(convert_base("0", 2, 10), "0")

    def test_decimal_to_hexadecimal(self):
        """Test conversion from decimal to hexadecimal."""
        self.assertEqual(convert_base("255", 10, 16), "ff")
        self.assertEqual(convert_base("16", 10, 16), "10")
        self.assertEqual(convert_base("4095", 10, 16), "fff")

    def test_hexadecimal_to_decimal(self):
        """Test conversion from hexadecimal to decimal."""
        self.assertEqual(convert_base("ff", 16, 10), "255")
        self.assertEqual(convert_base("FF", 16, 10), "255")
        self.assertEqual(convert_base("10", 16, 10), "16")

    def test_octal_conversions(self):
        """Test conversions involving octal base."""
        self.assertEqual(convert_base("10", 10, 8), "12")
        self.assertEqual(convert_base("12", 8, 10), "10")
        self.assertEqual(convert_base("77", 8, 10), "63")

    def test_arbitrary_base_conversions(self):
        """Test conversions between arbitrary bases."""
        self.assertEqual(convert_base("10", 5, 3), "102")
        self.assertEqual(convert_base("zz", 36, 10), "1295")
        self.assertEqual(convert_base("100", 7, 13), "31")

    def test_zero_value(self):
        """Test conversion of zero across different bases."""
        self.assertEqual(convert_base("0", 10, 2), "0")
        self.assertEqual(convert_base("0", 2, 16), "0")
        self.assertEqual(convert_base("0", 16, 8), "0")

    def test_case_insensitivity(self):
        """Test that hexadecimal input is case-insensitive."""
        self.assertEqual(convert_base("ABC", 16, 10), convert_base("abc", 16, 10))
        self.assertEqual(convert_base("DeAdBeEf", 16, 2), convert_base("deadbeef", 16, 2))

    def test_large_numbers(self):
        """Test conversion of large numbers."""
        self.assertEqual(convert_base("1000000", 10, 16), "f4240")
        self.assertEqual(convert_base("f4240", 16, 10), "1000000")

    def test_invalid_digit_for_base(self):
        """Test that invalid digits for a base raise ValueError."""
        with self.assertRaises(ValueError):
            convert_base("2", 2, 10)  # '2' is invalid in base 2
        with self.assertRaises(ValueError):
            convert_base("g", 16, 10)  # 'g' is invalid in base 16
        with self.assertRaises(ValueError):
            convert_base("8", 8, 10)  # '8' is invalid in base 8

    def test_negative_numbers(self):
        """Test conversion of negative numbers."""
        self.assertEqual(convert_base("-10", 10, 2), "-1010")
        self.assertEqual(convert_base("-ff", 16, 10), "-255")
        self.assertEqual(convert_base("-1010", 2, 10), "-10")


class TestMain(unittest.TestCase):
    """Unit tests for main CLI function."""

    @patch('sys.argv', ['cli.py', '255', '10', '16'])
    def test_main_basic_conversion(self):
        """Test main function with valid arguments."""
        with patch('builtins.print') as mock_print:
            main()
            mock_print.assert_called_once_with("ff")

    @patch('sys.argv', ['cli.py', '1010', '2', '10'])
    def test_main_binary_to_decimal(self):
        """Test main function for binary to decimal conversion."""
        with patch('builtins.print') as mock_print:
            main()
            mock_print.assert_called_once_with("10")

    @patch('sys.argv', ['cli.py', '255'])
    def test_main_insufficient_args(self):
        """Test main function with insufficient arguments."""
        with self.assertRaises(SystemExit):
            main()

    @patch('sys.argv', ['cli.py', 'invalid', '10', '2'])
    def test_main_invalid_number(self):
        """Test main function with invalid number format."""
        with patch('builtins.print') as mock_print:
            with self.assertRaises(SystemExit):
                main()

    @patch('sys.argv', ['cli.py', '10', '10', '37'])
    def test_main_invalid_base(self):
        """Test main function with base out of range."""
        with patch('builtins.print') as mock_print:
            with self.assertRaises(SystemExit):
                main()


if __name__ == "__main__":
    unittest.main()
