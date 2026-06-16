import unittest
from negative_convert import negative_convert


class TestNegativeConvert(unittest.TestCase):
    """Test suite for negative number base conversion."""

    def test_negative_decimal_to_binary(self):
        """Test converting negative decimal to binary."""
        self.assertEqual(negative_convert("-10", 10, 2), "-1010")
        self.assertEqual(negative_convert("-1", 10, 2), "-1")
        self.assertEqual(negative_convert("-255", 10, 2), "-11111111")

    def test_negative_decimal_to_hex(self):
        """Test converting negative decimal to hexadecimal."""
        self.assertEqual(negative_convert("-255", 10, 16), "-FF")
        self.assertEqual(negative_convert("-16", 10, 16), "-10")
        self.assertEqual(negative_convert("-4095", 10, 16), "-FFF")

    def test_negative_hex_to_decimal(self):
        """Test converting negative hexadecimal to decimal."""
        self.assertEqual(negative_convert("-FF", 16, 10), "-255")
        self.assertEqual(negative_convert("-A", 16, 10), "-10")
        self.assertEqual(negative_convert("-1F", 16, 10), "-31")

    def test_negative_binary_to_decimal(self):
        """Test converting negative binary to decimal."""
        self.assertEqual(negative_convert("-1010", 2, 10), "-10")
        self.assertEqual(negative_convert("-1", 2, 10), "-1")
        self.assertEqual(negative_convert("-11111111", 2, 10), "-255")

    def test_negative_octal_to_decimal(self):
        """Test converting negative octal to decimal."""
        self.assertEqual(negative_convert("-77", 8, 10), "-63")
        self.assertEqual(negative_convert("-10", 8, 10), "-8")
        self.assertEqual(negative_convert("-777", 8, 10), "-511")

    def test_negative_between_bases(self):
        """Test converting negative numbers between non-decimal bases."""
        self.assertEqual(negative_convert("-FF", 16, 2), "-11111111")
        self.assertEqual(negative_convert("-1010", 2, 16), "-A")
        self.assertEqual(negative_convert("-77", 8, 16), "-3F")

    def test_negative_zero(self):
        """Test that negative zero is handled correctly."""
        self.assertEqual(negative_convert("-0", 10, 2), "0")
        self.assertEqual(negative_convert("-0", 16, 10), "0")

    def test_negative_large_numbers(self):
        """Test converting large negative numbers."""
        self.assertEqual(negative_convert("-1000000", 10, 16), "-F4240")
        self.assertEqual(negative_convert("-FFFFFFFF", 16, 10), "-4294967295")

    def test_negative_base_36(self):
        """Test negative conversions with base 36."""
        self.assertEqual(negative_convert("-Z", 36, 10), "-35")
        self.assertEqual(negative_convert("-100", 10, 36), "-2S")

    def test_edge_cases(self):
        """Test edge cases for negative conversions."""
        self.assertEqual(negative_convert("-1", 10, 10), "-1")
        self.assertEqual(negative_convert("-1", 2, 2), "-1")
        self.assertEqual(negative_convert("-1", 36, 36), "-1")


if __name__ == "__main__":
    unittest.main()
