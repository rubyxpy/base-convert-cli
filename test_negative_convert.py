import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from negative_convert import convert_negative_base


class TestNegativeConvert(unittest.TestCase):
    """Test suite for negative number base conversion."""

    def test_negative_decimal_to_binary(self):
        """Test converting negative decimal to binary."""
        result = convert_negative_base("-10", 10, 2)
        self.assertEqual(result, "-1010")

    def test_negative_decimal_to_hex(self):
        """Test converting negative decimal to hexadecimal."""
        result = convert_negative_base("-255", 10, 16)
        self.assertEqual(result, "-FF")

    def test_negative_hex_to_decimal(self):
        """Test converting negative hexadecimal to decimal."""
        result = convert_negative_base("-FF", 16, 10)
        self.assertEqual(result, "-255")

    def test_negative_binary_to_octal(self):
        """Test converting negative binary to octal."""
        result = convert_negative_base("-11111111", 2, 8)
        self.assertEqual(result, "-377")

    def test_negative_zero(self):
        """Test that negative zero is handled as zero."""
        result = convert_negative_base("-0", 10, 2)
        self.assertIn(result, ["0", "-0"])

    def test_negative_one(self):
        """Test converting negative one between bases."""
        result = convert_negative_base("-1", 10, 16)
        self.assertEqual(result, "-1")

    def test_negative_large_number(self):
        """Test converting large negative number."""
        result = convert_negative_base("-1000", 10, 16)
        self.assertEqual(result, "-3E8")

    def test_negative_base36_to_decimal(self):
        """Test converting negative base36 to decimal."""
        result = convert_negative_base("-Z", 36, 10)
        self.assertEqual(result, "-35")

    def test_negative_decimal_to_base36(self):
        """Test converting negative decimal to base36."""
        result = convert_negative_base("-35", 10, 36)
        self.assertEqual(result, "-Z")

    def test_negative_same_base(self):
        """Test negative number with same input and output base."""
        result = convert_negative_base("-123", 10, 10)
        self.assertEqual(result, "-123")

    def test_negative_binary_to_decimal(self):
        """Test converting negative binary to decimal."""
        result = convert_negative_base("-1010", 2, 10)
        self.assertEqual(result, "-10")

    def test_negative_octal_to_hex(self):
        """Test converting negative octal to hexadecimal."""
        result = convert_negative_base("-77", 8, 16)
        self.assertEqual(result, "-3F")

    def test_negative_with_lowercase_hex(self):
        """Test negative hex conversion with lowercase input."""
        result = convert_negative_base("-ff", 16, 10)
        self.assertEqual(result, "-255")

    def test_negative_small_to_large_base(self):
        """Test converting negative from small to large base."""
        result = convert_negative_base("-10", 2, 10)
        self.assertEqual(result, "-2")

    def test_negative_large_to_small_base(self):
        """Test converting negative from large to small base."""
        result = convert_negative_base("-100", 10, 2)
        self.assertEqual(result, "-1100100")


if __name__ == "__main__":
    unittest.main()
