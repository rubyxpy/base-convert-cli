import unittest
from zero_safe_convert import zero_safe_convert


class TestZeroSafeConvert(unittest.TestCase):
    """Test suite for zero-safe base conversion utility."""

    def test_zero_conversion(self):
        """Test that zero converts to '0' in any base."""
        self.assertEqual(zero_safe_convert('0', 10, 2), '0')
        self.assertEqual(zero_safe_convert('0', 10, 16), '0')
        self.assertEqual(zero_safe_convert('0', 2, 10), '0')
        self.assertEqual(zero_safe_convert('0', 16, 8), '0')

    def test_basic_conversions(self):
        """Test basic non-zero conversions."""
        self.assertEqual(zero_safe_convert('10', 10, 2), '1010')
        self.assertEqual(zero_safe_convert('FF', 16, 10), '255')
        self.assertEqual(zero_safe_convert('1010', 2, 10), '10')

    def test_same_base_conversion(self):
        """Test conversion when source and target bases are the same."""
        self.assertEqual(zero_safe_convert('0', 10, 10), '0')
        self.assertEqual(zero_safe_convert('42', 10, 10), '42')
        self.assertEqual(zero_safe_convert('ABC', 16, 16), 'ABC')

    def test_leading_zeros(self):
        """Test handling of leading zeros."""
        self.assertEqual(zero_safe_convert('00', 10, 2), '0')
        self.assertEqual(zero_safe_convert('000', 10, 16), '0')
        self.assertEqual(zero_safe_convert('0010', 10, 2), '1010')

    def test_case_insensitive_hex(self):
        """Test that hexadecimal letters are handled case-insensitively."""
        self.assertEqual(zero_safe_convert('ff', 16, 10), '255')
        self.assertEqual(zero_safe_convert('FF', 16, 10), '255')
        self.assertEqual(zero_safe_convert('aB', 16, 10), '171')

    def test_large_numbers(self):
        """Test conversion of large numbers."""
        self.assertEqual(zero_safe_convert('1000', 10, 2), '1111101000')
        self.assertEqual(zero_safe_convert('FFFF', 16, 10), '65535')

    def test_invalid_digit_for_base(self):
        """Test that invalid digits for a base raise ValueError."""
        with self.assertRaises(ValueError):
            zero_safe_convert('2', 2, 10)  # '2' is not valid in base 2
        with self.assertRaises(ValueError):
            zero_safe_convert('G', 16, 10)  # 'G' is not valid in base 16

    def test_invalid_base(self):
        """Test that invalid bases raise ValueError."""
        with self.assertRaises(ValueError):
            zero_safe_convert('10', 1, 10)  # Base must be >= 2
        with self.assertRaises(ValueError):
            zero_safe_convert('10', 10, 37)  # Base must be <= 36

    def test_empty_string(self):
        """Test that empty string is handled as zero."""
        result = zero_safe_convert('', 10, 2)
        self.assertEqual(result, '0')

    def test_base_36(self):
        """Test maximum supported base (36)."""
        self.assertEqual(zero_safe_convert('Z', 36, 10), '35')
        self.assertEqual(zero_safe_convert('10', 36, 10), '36')


if __name__ == '__main__':
    unittest.main()
