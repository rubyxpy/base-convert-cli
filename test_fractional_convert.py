import unittest
from fractional_convert import fractional_convert


class TestFractionalConvert(unittest.TestCase):
    """Test suite for fractional base conversion functionality."""

    def test_decimal_to_binary_simple(self):
        """Test converting decimal fraction to binary."""
        result = fractional_convert("0.5", 10, 2)
        self.assertEqual(result, "0.1")

    def test_decimal_to_binary_complex(self):
        """Test converting complex decimal fraction to binary."""
        result = fractional_convert("0.25", 10, 2)
        self.assertEqual(result, "0.01")

    def test_decimal_to_binary_recurring(self):
        """Test converting recurring decimal to binary with precision limit."""
        result = fractional_convert("0.1", 10, 2, precision=10)
        self.assertEqual(result, "0.0001100110")

    def test_binary_to_decimal(self):
        """Test converting binary fraction to decimal."""
        result = fractional_convert("0.1", 2, 10)
        self.assertEqual(result, "0.5")

    def test_decimal_to_hexadecimal(self):
        """Test converting decimal fraction to hexadecimal."""
        result = fractional_convert("0.5", 10, 16)
        self.assertEqual(result, "0.8")

    def test_hexadecimal_to_decimal(self):
        """Test converting hexadecimal fraction to decimal."""
        result = fractional_convert("0.8", 16, 10)
        self.assertEqual(result, "0.5")

    def test_decimal_to_octal(self):
        """Test converting decimal fraction to octal."""
        result = fractional_convert("0.125", 10, 8)
        self.assertEqual(result, "0.1")

    def test_octal_to_decimal(self):
        """Test converting octal fraction to decimal."""
        result = fractional_convert("0.1", 8, 10)
        self.assertEqual(result, "0.125")

    def test_with_integer_part(self):
        """Test converting number with both integer and fractional parts."""
        result = fractional_convert("3.5", 10, 2)
        self.assertEqual(result, "11.1")

    def test_precision_parameter(self):
        """Test that precision parameter limits output length."""
        result = fractional_convert("0.333333", 10, 2, precision=5)
        # Should have at most 5 digits after decimal point
        fractional_part = result.split(".")[1] if "." in result else ""
        self.assertLessEqual(len(fractional_part), 5)

    def test_zero_fractional_part(self):
        """Test converting number with zero fractional part."""
        result = fractional_convert("5.0", 10, 2)
        self.assertEqual(result, "101.0")

    def test_pure_fractional(self):
        """Test converting pure fractional number (no integer part)."""
        result = fractional_convert("0.75", 10, 2)
        self.assertEqual(result, "0.11")

    def test_base_3_conversion(self):
        """Test conversion involving base 3."""
        result = fractional_convert("0.333333", 10, 3, precision=3)
        self.assertEqual(result, "0.1")

    def test_large_base_conversion(self):
        """Test conversion with larger bases."""
        result = fractional_convert("0.5", 10, 36)
        # In base 36, 0.5 decimal should convert properly
        self.assertIsInstance(result, str)
        self.assertIn(".", result)

    def test_invalid_input_not_numeric(self):
        """Test that invalid input raises appropriate error."""
        with self.assertRaises((ValueError, AttributeError)):
            fractional_convert("abc.def", 10, 2)

    def test_invalid_base_too_small(self):
        """Test that base less than 2 raises error."""
        with self.assertRaises(ValueError):
            fractional_convert("0.5", 1, 10)

    def test_invalid_base_too_large(self):
        """Test that base greater than 36 raises error."""
        with self.assertRaises(ValueError):
            fractional_convert("0.5", 10, 37)


if __name__ == "__main__":
    unittest.main()
