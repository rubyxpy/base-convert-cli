import pytest
from validate import validate_base, validate_number, ValidationError


class TestValidateBase:
    """Test suite for base validation."""

    def test_valid_bases(self):
        """Test that valid bases are accepted."""
        for base in [2, 8, 10, 16, 36]:
            assert validate_base(base) == base

    def test_minimum_base(self):
        """Test that base 2 is the minimum valid base."""
        assert validate_base(2) == 2

    def test_maximum_base(self):
        """Test that base 36 is the maximum valid base."""
        assert validate_base(36) == 36

    def test_base_too_low(self):
        """Test that base less than 2 raises ValidationError."""
        with pytest.raises(ValidationError, match="Base must be between 2 and 36"):
            validate_base(1)
        with pytest.raises(ValidationError, match="Base must be between 2 and 36"):
            validate_base(0)
        with pytest.raises(ValidationError, match="Base must be between 2 and 36"):
            validate_base(-5)

    def test_base_too_high(self):
        """Test that base greater than 36 raises ValidationError."""
        with pytest.raises(ValidationError, match="Base must be between 2 and 36"):
            validate_base(37)
        with pytest.raises(ValidationError, match="Base must be between 2 and 36"):
            validate_base(100)

    def test_non_integer_base(self):
        """Test that non-integer base raises appropriate error."""
        with pytest.raises((ValidationError, TypeError)):
            validate_base(10.5)
        with pytest.raises((ValidationError, TypeError)):
            validate_base("10")


class TestValidateNumber:
    """Test suite for number validation."""

    def test_valid_decimal_numbers(self):
        """Test that valid decimal numbers are accepted."""
        assert validate_number("123", 10) == "123"
        assert validate_number("0", 10) == "0"
        assert validate_number("999", 10) == "999"

    def test_valid_binary_numbers(self):
        """Test that valid binary numbers are accepted."""
        assert validate_number("101", 2) == "101"
        assert validate_number("0", 2) == "0"
        assert validate_number("1111", 2) == "1111"

    def test_valid_hexadecimal_numbers(self):
        """Test that valid hexadecimal numbers are accepted."""
        assert validate_number("1A2B", 16) == "1A2B"
        assert validate_number("DEAD", 16) == "DEAD"
        assert validate_number("cafe", 16) == "cafe"
        assert validate_number("F0", 16) == "F0"

    def test_valid_base36_numbers(self):
        """Test that valid base-36 numbers are accepted."""
        assert validate_number("Z", 36) == "Z"
        assert validate_number("ABC123", 36) == "ABC123"
        assert validate_number("xyz", 36) == "xyz"

    def test_negative_numbers(self):
        """Test that negative numbers are accepted."""
        assert validate_number("-123", 10) == "-123"
        assert validate_number("-101", 2) == "-101"
        assert validate_number("-FF", 16) == "-FF"

    def test_fractional_numbers(self):
        """Test that fractional numbers are accepted."""
        assert validate_number("123.456", 10) == "123.456"
        assert validate_number("101.101", 2) == "101.101"
        assert validate_number("A.B", 16) == "A.B"

    def test_negative_fractional_numbers(self):
        """Test that negative fractional numbers are accepted."""
        assert validate_number("-123.456", 10) == "-123.456"
        assert validate_number("-101.101", 2) == "-101.101"

    def test_invalid_digit_for_base(self):
        """Test that invalid digits for a base raise ValidationError."""
        with pytest.raises(ValidationError, match="Invalid digit.*for base"):
            validate_number("102", 2)
        with pytest.raises(ValidationError, match="Invalid digit.*for base"):
            validate_number("89", 8)
        with pytest.raises(ValidationError, match="Invalid digit.*for base"):
            validate_number("G", 16)
        with pytest.raises(ValidationError, match="Invalid digit.*for base"):
            validate_number("Z", 10)

    def test_empty_number(self):
        """Test that empty string raises ValidationError."""
        with pytest.raises(ValidationError, match="Number cannot be empty"):
            validate_number("", 10)

    def test_only_negative_sign(self):
        """Test that only a negative sign raises ValidationError."""
        with pytest.raises(ValidationError, match="Invalid number format"):
            validate_number("-", 10)

    def test_only_decimal_point(self):
        """Test that only a decimal point raises ValidationError."""
        with pytest.raises(ValidationError, match="Invalid number format"):
            validate_number(".", 10)

    def test_multiple_decimal_points(self):
        """Test that multiple decimal points raise ValidationError."""
        with pytest.raises(ValidationError, match="Multiple decimal points"):
            validate_number("12.34.56", 10)

    def test_multiple_negative_signs(self):
        """Test that multiple negative signs raise ValidationError."""
        with pytest.raises(ValidationError, match="Invalid.*negative sign"):
            validate_number("--123", 10)
        with pytest.raises(ValidationError, match="Invalid.*negative sign"):
            validate_number("1-23", 10)

    def test_whitespace_handling(self):
        """Test that whitespace is handled correctly."""
        assert validate_number(" 123 ", 10) == " 123 "
        assert validate_number("\t456\n", 10) == "\t456\n"

    def test_case_insensitive(self):
        """Test that letter case doesn't matter for bases > 10."""
        assert validate_number("abc", 16) == "abc"
        assert validate_number("ABC", 16) == "ABC"
        assert validate_number("AbC", 16) == "AbC"


class TestEdgeCases:
    """Test suite for edge cases and integration."""

    def test_zero_in_all_bases(self):
        """Test that zero is valid in all bases."""
        for base in range(2, 37):
            assert validate_number("0", base) == "0"

    def test_largest_digit_for_each_base(self):
        """Test that the largest valid digit for each base is accepted."""
        assert validate_number("1", 2) == "1"
        assert validate_number("7", 8) == "7"
        assert validate_number("9", 10) == "9"
        assert validate_number("F", 16) == "F"
        assert validate_number("Z", 36) == "Z"

    def test_just_above_largest_digit(self):
        """Test that digits just above the largest valid digit are rejected."""
        with pytest.raises(ValidationError):
            validate_number("2", 2)
        with pytest.raises(ValidationError):
            validate_number("8", 8)
        with pytest.raises(ValidationError):
            validate_number("A", 10)
