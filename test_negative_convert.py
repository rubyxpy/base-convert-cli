import pytest
from negative_convert import convert_negative


class TestNegativeConvert:
    """Comprehensive test suite for negative number base conversion."""

    def test_negative_decimal_to_binary(self):
        """Test converting negative decimal to binary."""
        assert convert_negative(-5, 10, 2) == "-101"
        assert convert_negative(-1, 10, 2) == "-1"
        assert convert_negative(-255, 10, 2) == "-11111111"

    def test_negative_decimal_to_hex(self):
        """Test converting negative decimal to hexadecimal."""
        assert convert_negative(-15, 10, 16) == "-F"
        assert convert_negative(-255, 10, 16) == "-FF"
        assert convert_negative(-4096, 10, 16) == "-1000"

    def test_negative_hex_to_decimal(self):
        """Test converting negative hexadecimal to decimal."""
        assert convert_negative("-F", 16, 10) == "-15"
        assert convert_negative("-FF", 16, 10) == "-255"
        assert convert_negative("-A", 16, 10) == "-10"

    def test_negative_binary_to_octal(self):
        """Test converting negative binary to octal."""
        assert convert_negative("-1010", 2, 8) == "-12"
        assert convert_negative("-111111", 2, 8) == "-77"
        assert convert_negative("-1000000", 2, 8) == "-100"

    def test_negative_octal_to_binary(self):
        """Test converting negative octal to binary."""
        assert convert_negative("-7", 8, 2) == "-111"
        assert convert_negative("-17", 8, 2) == "-1111"
        assert convert_negative("-100", 8, 2) == "-1000000"

    def test_negative_same_base(self):
        """Test converting negative numbers with same source and target base."""
        assert convert_negative("-123", 10, 10) == "-123"
        assert convert_negative("-FF", 16, 16) == "-FF"
        assert convert_negative("-101", 2, 2) == "-101"

    def test_negative_one(self):
        """Test converting negative one across different bases."""
        assert convert_negative(-1, 10, 2) == "-1"
        assert convert_negative("-1", 2, 10) == "-1"
        assert convert_negative("-1", 16, 10) == "-1"
        assert convert_negative(-1, 10, 8) == "-1"

    def test_negative_large_numbers(self):
        """Test converting large negative numbers."""
        assert convert_negative(-1000000, 10, 16) == "-F4240"
        assert convert_negative("-FFFFFF", 16, 10) == "-16777215"
        assert convert_negative(-999999, 10, 2) == "-11110100001000111111"

    def test_negative_base_range(self):
        """Test negative conversion across various base ranges."""
        # Base 2 to base 36
        assert convert_negative("-1010", 2, 36) == "-A"
        # Base 36 to base 2
        assert convert_negative("-Z", 36, 2) == "-100011"
        # Base 7 to base 13
        assert convert_negative("-123", 7, 13) == "-4C"

    def test_negative_with_leading_zeros(self):
        """Test negative numbers with leading zeros are handled correctly."""
        assert convert_negative("-00101", 2, 10) == "-5"
        assert convert_negative("-00FF", 16, 10) == "-255"
        assert convert_negative("-0077", 8, 10) == "-63"

    def test_invalid_base_range(self):
        """Test that invalid base ranges raise appropriate errors."""
        with pytest.raises(ValueError):
            convert_negative(-10, 1, 10)  # Base too low
        with pytest.raises(ValueError):
            convert_negative(-10, 10, 37)  # Base too high
        with pytest.raises(ValueError):
            convert_negative(-10, 37, 10)  # Source base too high

    def test_invalid_digit_for_base(self):
        """Test that invalid digits for the given base raise errors."""
        with pytest.raises(ValueError):
            convert_negative("-2", 2, 10)  # '2' invalid for binary
        with pytest.raises(ValueError):
            convert_negative("-G", 16, 10)  # 'G' invalid for hex
        with pytest.raises(ValueError):
            convert_negative("-8", 8, 10)  # '8' invalid for octal

    def test_empty_string(self):
        """Test that empty or invalid strings raise errors."""
        with pytest.raises(ValueError):
            convert_negative("", 10, 2)
        with pytest.raises(ValueError):
            convert_negative("-", 10, 2)

    def test_positive_numbers_rejected(self):
        """Test that positive numbers are rejected by negative converter."""
        with pytest.raises(ValueError):
            convert_negative("5", 10, 2)
        with pytest.raises(ValueError):
            convert_negative(5, 10, 2)
