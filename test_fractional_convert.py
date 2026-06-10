"""Test suite for fractional base conversion functionality."""

import unittest
from fractional_convert import convert_fractional


class TestFractionalConvert(unittest.TestCase):
    """Test cases for fractional number base conversion."""

    def test_decimal_to_binary_fraction(self):
        """Test converting decimal fraction to binary."""
        result = convert_fractional("0.5", 10, 2)
        self.assertEqual(result, "0.1")

    def test_decimal_to_binary_complex_fraction(self):
        """Test converting complex decimal fraction to binary."""
        result = convert_fractional("0.25", 10, 2)
        self.assertEqual(result, "0.01")

    def test_decimal_to_hex_fraction(self):
        """Test converting decimal fraction to hexadecimal."""
        result = convert_fractional("0.5", 10, 16)
        self.assertEqual(result, "0.8")

    def test_binary_to_decimal_fraction(self):
        """Test converting binary fraction to decimal."""
        result = convert_fractional("0.1", 2, 10)
        self.assertEqual(result, "0.5")

    def test_hex_to_decimal_fraction(self):
        """Test converting hexadecimal fraction to decimal."""
        result = convert_fractional("0.8", 16, 10)
        self.assertEqual(result, "0.5")

    def test_whole_and_fractional_part(self):
        """Test converting numbers with both whole and fractional parts."""
        result = convert_fractional("3.5", 10, 2)
        self.assertEqual(result, "11.1")

    def test_octal_to_binary(self):
        """Test converting octal fraction to binary."""
        result = convert_fractional("0.4", 8, 2)
        self.assertEqual(result, "0.1")

    def test_zero_fractional_part(self):
        """Test converting number with zero fractional part."""
        result = convert_fractional("5.0", 10, 2)
        self.assertEqual(result, "101.0")

    def test_repeating_fraction_truncation(self):
        """Test that repeating fractions are properly truncated."""
        result = convert_fractional("0.1", 10, 2, precision=10)
        # 0.1 in decimal = 0.0001100110... in binary (repeating)
        self.assertTrue(result.startswith("0.00011001"))
        self.assertTrue(len(result.split('.')[1]) <= 10)

    def test_base_36_conversion(self):
        """Test conversion with maximum base 36."""
        result = convert_fractional("10.5", 10, 36)
        self.assertEqual(result, "A.I")

    def test_multiple_fractional_digits(self):
        """Test conversion with multiple fractional digits."""
        result = convert_fractional("0.125", 10, 2)
        self.assertEqual(result, "0.001")

    def test_large_whole_number_with_fraction(self):
        """Test conversion of large number with fractional part."""
        result = convert_fractional("255.5", 10, 16)
        self.assertEqual(result, "FF.8")

    def test_precision_parameter(self):
        """Test that precision parameter limits fractional digits."""
        result = convert_fractional("0.333333", 10, 2, precision=5)
        fractional_part = result.split('.')[1]
        self.assertLessEqual(len(fractional_part), 5)

    def test_base_2_to_base_8(self):
        """Test direct conversion from binary to octal."""
        result = convert_fractional("11.101", 2, 8)
        self.assertEqual(result, "3.5")

    def test_invalid_digit_for_base(self):
        """Test that invalid digits for source base raise error."""
        with self.assertRaises(ValueError):
            convert_fractional("2.5", 2, 10)

    def test_base_out_of_range_low(self):
        """Test that base below 2 raises error."""
        with self.assertRaises(ValueError):
            convert_fractional("1.5", 1, 10)

    def test_base_out_of_range_high(self):
        """Test that base above 36 raises error."""
        with self.assertRaises(ValueError):
            convert_fractional("1.5", 10, 37)


if __name__ == "__main__":
    unittest.main()
