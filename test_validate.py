import pytest
from validate import validate_base, validate_number, ValidationError


class TestValidateBase:
    """Test suite for base validation."""

    def test_valid_binary_base(self):
        """Test that binary base (2) is valid."""
        assert validate_base(2) == 2

    def test_valid_decimal_base(self):
        """Test that decimal base (10) is valid."""
        assert validate_base(10) == 10

    def test_valid_hexadecimal_base(self):
        """Test that hexadecimal base (16) is valid."""
        assert validate_base(16) == 16

    def test_valid_max_base(self):
        """Test that maximum base (36) is valid."""
        assert validate_base(36) == 36

    def test_base_below_minimum(self):
        """Test that base below 2 raises ValidationError."""
        with pytest.raises(ValidationError, match="Base must be between 2 and 36"):
            validate_base(1)

    def test_base_zero(self):
        """Test that base 0 raises ValidationError."""
        with pytest.raises(ValidationError, match="Base must be between 2 and 36"):
            validate_base(0)

    def test_base_negative(self):
        """Test that negative base raises ValidationError."""
        with pytest.raises(ValidationError, match="Base must be between 2 and 36"):
            validate_base(-5)

    def test_base_above_maximum(self):
        """Test that base above 36 raises ValidationError."""
        with pytest.raises(ValidationError, match="Base must be between 2 and 36"):
            validate_base(37)

    def test_base_much_too_large(self):
        """Test that very large base raises ValidationError."""
        with pytest.raises(ValidationError, match="Base must be between 2 and 36"):
            validate_base(100)

    def test_base_non_integer_string(self):
        """Test that string base raises TypeError or ValidationError."""
        with pytest.raises((TypeError, ValidationError)):
            validate_base("10")

    def test_base_float(self):
        """Test that float base raises TypeError or ValidationError."""
        with pytest.raises((TypeError, ValidationError)):
            validate_base(10.5)

    def test_base_none(self):
        """Test that None base raises TypeError or ValidationError."""
        with pytest.raises((TypeError, ValidationError)):
            validate_base(None)


class TestValidateNumber:
    """Test suite for number validation."""

    def test_valid_binary_number(self):
        """Test valid binary number."""
        assert validate_number("101", 2) == "101"

    def test_valid_decimal_number(self):
        """Test valid decimal number."""
        assert validate_number("123", 10) == "123"

    def test_valid_hexadecimal_number(self):
        """Test valid hexadecimal number."""
        assert validate_number("1A2F", 16) == "1A2F"

    def test_valid_lowercase_hex(self):
        """Test valid lowercase hexadecimal number."""
        assert validate_number("abc", 16) == "abc"

    def test_valid_uppercase_hex(self):
        """Test valid uppercase hexadecimal number."""
        assert validate_number("ABC", 16) == "ABC"

    def test_valid_mixed_case_hex(self):
        """Test valid mixed case hexadecimal number."""
        assert validate_number("AbC", 16) == "AbC"

    def test_valid_base36_with_z(self):
        """Test valid base 36 number with Z."""
        assert validate_number("Z", 36) == "Z"

    def test_valid_negative_number(self):
        """Test valid negative number."""
        assert validate_number("-101", 2) == "-101"

    def test_valid_fractional_number(self):
        """Test valid fractional number."""
        assert validate_number("10.11", 2) == "10.11"

    def test_valid_negative_fractional(self):
        """Test valid negative fractional number."""
        assert validate_number("-10.5", 10) == "-10.5"

    def test_valid_zero(self):
        """Test valid zero."""
        assert validate_number("0", 10) == "0"

    def test_empty_string(self):
        """Test that empty string raises ValidationError."""
        with pytest.raises(ValidationError, match="Number cannot be empty"):
            validate_number("", 10)

    def test_invalid_digit_for_base(self):
        """Test that digit not valid for base raises ValidationError."""
        with pytest.raises(ValidationError, match="Invalid digit"):
            validate_number("2", 2)

    def test_invalid_binary_digit(self):
        """Test that invalid binary digit raises ValidationError."""
        with pytest.raises(ValidationError, match="Invalid digit"):
            validate_number("102", 2)

    def test_invalid_letter_for_decimal(self):
        """Test that letter in decimal raises ValidationError."""
        with pytest.raises(ValidationError, match="Invalid digit"):
            validate_number("12A", 10)

    def test_invalid_letter_beyond_base(self):
        """Test that letter beyond base range raises ValidationError."""
        with pytest.raises(ValidationError, match="Invalid digit"):
            validate_number("G", 16)

    def test_multiple_decimal_points(self):
        """Test that multiple decimal points raise ValidationError."""
        with pytest.raises(ValidationError, match="Multiple decimal points"):
            validate_number("10.5.2", 10)

    def test_multiple_negative_signs(self):
        """Test that multiple negative signs raise ValidationError."""
        with pytest.raises(ValidationError, match="Multiple negative signs"):
            validate_number("--10", 10)

    def test_negative_sign_not_at_start(self):
        """Test that negative sign not at start raises ValidationError."""
        with pytest.raises(ValidationError, match="Negative sign must be at the beginning"):
            validate_number("10-", 10)

    def test_negative_sign_after_decimal(self):
        """Test that negative sign after decimal raises ValidationError."""
        with pytest.raises(ValidationError, match="Negative sign must be at the beginning"):
            validate_number("10.-5", 10)

    def test_only_negative_sign(self):
        """Test that only negative sign raises ValidationError."""
        with pytest.raises(ValidationError, match="Number cannot be empty"):
            validate_number("-", 10)

    def test_only_decimal_point(self):
        """Test that only decimal point raises ValidationError."""
        with pytest.raises(ValidationError, match="Invalid digit"):
            validate_number(".", 10)

    def test_whitespace_number(self):
        """Test that whitespace raises ValidationError."""
        with pytest.raises(ValidationError, match="Invalid digit"):
            validate_number(" 10 ", 10)

    def test_special_characters(self):
        """Test that special characters raise ValidationError."""
        with pytest.raises(ValidationError, match="Invalid digit"):
            validate_number("10@5", 10)

    def test_number_none(self):
        """Test that None number raises TypeError or ValidationError."""
        with pytest.raises((TypeError, ValidationError)):
            validate_number(None, 10)

    def test_number_integer_type(self):
        """Test that integer type raises TypeError or gets converted."""
        with pytest.raises((TypeError, AttributeError)):
            validate_number(123, 10)
