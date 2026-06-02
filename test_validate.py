"""Unit tests for the validate module."""

import unittest
from validate import is_valid_base, is_valid_number_for_base, validate_conversion


class TestIsValidBase(unittest.TestCase):
    """Test cases for is_valid_base function."""

    def test_valid_bases(self):
        """Test that valid bases (2-36) return True."""
        for base in [2, 8, 10, 16, 36]:
            with self.subTest(base=base):
                self.assertTrue(is_valid_base(base))

    def test_invalid_low_base(self):
        """Test that bases less than 2 return False."""
        for base in [0, 1, -1, -10]:
            with self.subTest(base=base):
                self.assertFalse(is_valid_base(base))

    def test_invalid_high_base(self):
        """Test that bases greater than 36 return False."""
        for base in [37, 50, 100]:
            with self.subTest(base=base):
                self.assertFalse(is_valid_base(base))

    def test_edge_cases(self):
        """Test edge cases at boundaries."""
        self.assertTrue(is_valid_base(2))
        self.assertTrue(is_valid_base(36))
        self.assertFalse(is_valid_base(1))
        self.assertFalse(is_valid_base(37))


class TestIsValidNumberForBase(unittest.TestCase):
    """Test cases for is_valid_number_for_base function."""

    def test_valid_binary_numbers(self):
        """Test valid binary numbers."""
        self.assertTrue(is_valid_number_for_base('0', 2))
        self.assertTrue(is_valid_number_for_base('1', 2))
        self.assertTrue(is_valid_number_for_base('1010', 2))
        self.assertTrue(is_valid_number_for_base('11111111', 2))

    def test_invalid_binary_numbers(self):
        """Test invalid binary numbers."""
        self.assertFalse(is_valid_number_for_base('2', 2))
        self.assertFalse(is_valid_number_for_base('12', 2))
        self.assertFalse(is_valid_number_for_base('a', 2))

    def test_valid_decimal_numbers(self):
        """Test valid decimal numbers."""
        self.assertTrue(is_valid_number_for_base('0', 10))
        self.assertTrue(is_valid_number_for_base('123', 10))
        self.assertTrue(is_valid_number_for_base('9876543210', 10))

    def test_invalid_decimal_numbers(self):
        """Test invalid decimal numbers."""
        self.assertFalse(is_valid_number_for_base('a', 10))
        self.assertFalse(is_valid_number_for_base('12a', 10))

    def test_valid_hexadecimal_numbers(self):
        """Test valid hexadecimal numbers."""
        self.assertTrue(is_valid_number_for_base('0', 16))
        self.assertTrue(is_valid_number_for_base('a', 16))
        self.assertTrue(is_valid_number_for_base('A', 16))
        self.assertTrue(is_valid_number_for_base('1a2b3c', 16))
        self.assertTrue(is_valid_number_for_base('DEADBEEF', 16))

    def test_invalid_hexadecimal_numbers(self):
        """Test invalid hexadecimal numbers."""
        self.assertFalse(is_valid_number_for_base('g', 16))
        self.assertFalse(is_valid_number_for_base('1g', 16))
        self.assertFalse(is_valid_number_for_base('z', 16))

    def test_empty_string(self):
        """Test that empty string is invalid."""
        self.assertFalse(is_valid_number_for_base('', 10))
        self.assertFalse(is_valid_number_for_base('', 2))

    def test_base_36_numbers(self):
        """Test valid base-36 numbers."""
        self.assertTrue(is_valid_number_for_base('z', 36))
        self.assertTrue(is_valid_number_for_base('Z', 36))
        self.assertTrue(is_valid_number_for_base('xyz123', 36))

    def test_case_insensitivity(self):
        """Test that validation is case-insensitive."""
        self.assertTrue(is_valid_number_for_base('abc', 16))
        self.assertTrue(is_valid_number_for_base('ABC', 16))
        self.assertTrue(is_valid_number_for_base('AbC', 16))


class TestValidateConversion(unittest.TestCase):
    """Test cases for validate_conversion function."""

    def test_valid_conversion(self):
        """Test valid conversion parameters."""
        result = validate_conversion('1010', 2, 10)
        self.assertTrue(result['valid'])
        self.assertIsNone(result['error'])

    def test_invalid_from_base(self):
        """Test invalid from_base."""
        result = validate_conversion('123', 1, 10)
        self.assertFalse(result['valid'])
        self.assertIn('from_base', result['error'].lower())

    def test_invalid_to_base(self):
        """Test invalid to_base."""
        result = validate_conversion('123', 10, 50)
        self.assertFalse(result['valid'])
        self.assertIn('to_base', result['error'].lower())

    def test_invalid_number_for_base(self):
        """Test number with invalid digits for base."""
        result = validate_conversion('2', 2, 10)
        self.assertFalse(result['valid'])
        self.assertIn('invalid', result['error'].lower())

    def test_multiple_errors_prioritization(self):
        """Test that base validation comes before number validation."""
        result = validate_conversion('xyz', 1, 50)
        self.assertFalse(result['valid'])
        self.assertIsNotNone(result['error'])

    def test_valid_hex_to_decimal(self):
        """Test valid hexadecimal to decimal conversion."""
        result = validate_conversion('ff', 16, 10)
        self.assertTrue(result['valid'])
        self.assertIsNone(result['error'])

    def test_valid_decimal_to_binary(self):
        """Test valid decimal to binary conversion."""
        result = validate_conversion('255', 10, 2)
        self.assertTrue(result['valid'])
        self.assertIsNone(result['error'])


if __name__ == '__main__':
    unittest.main()
