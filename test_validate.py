import pytest
from validate import validate_base, validate_number, InvalidBaseError, InvalidNumberError


class TestValidateBase:
    """Test suite for base validation functionality."""

    def test_valid_base_2(self):
        """Test that base 2 is valid."""
        assert validate_base(2) is None

    def test_valid_base_10(self):
        """Test that base 10 is valid."""
        assert validate_base(10) is None

    def test_valid_base_16(self):
        """Test that base 16 is valid."""
        assert validate_base(16) is None

    def test_valid_base_36(self):
        """Test that base 36 is valid."""
        assert validate_base(36) is None

    def test_invalid_base_1(self):
        """Test that base 1 raises InvalidBaseError."""
        with pytest.raises(InvalidBaseError, match="Base must be between 2 and 36"):
            validate_base(1)

    def test_invalid_base_0(self):
        """Test that base 0 raises InvalidBaseError."""
        with pytest.raises(InvalidBaseError, match="Base must be between 2 and 36"):
            validate_base(0)

    def test_invalid_base_negative(self):
        """Test that negative base raises InvalidBaseError."""
        with pytest.raises(InvalidBaseError, match="Base must be between 2 and 36"):
            validate_base(-5)

    def test_invalid_base_37(self):
        """Test that base 37 raises InvalidBaseError."""
        with pytest.raises(InvalidBaseError, match="Base must be between 2 and 36"):
            validate_base(37)

    def test_invalid_base_100(self):
        """Test that base 100 raises InvalidBaseError."""
        with pytest.raises(InvalidBaseError, match="Base must be between 2 and 36"):
            validate_base(100)

    def test_base_string_integer(self):
        """Test that string representation of valid base works."""
        assert validate_base("10") is None

    def test_base_string_invalid(self):
        """Test that invalid string base raises InvalidBaseError."""
        with pytest.raises(InvalidBaseError):
            validate_base("invalid")


class TestValidateNumber:
    """Test suite for number validation functionality."""

    def test_valid_binary_number(self):
        """Test that binary number 1010 is valid in base 2."""
        assert validate_number("1010", 2) is None

    def test_valid_decimal_number(self):
        """Test that decimal number 123 is valid in base 10."""
        assert validate_number("123", 10) is None

    def test_valid_hex_number(self):
        """Test that hexadecimal number 1A2F is valid in base 16."""
        assert validate_number("1A2F", 16) is None

    def test_valid_hex_lowercase(self):
        """Test that lowercase hexadecimal is valid."""
        assert validate_number("1a2f", 16) is None

    def test_valid_base36_number(self):
        """Test that base 36 number with Z is valid."""
        assert validate_number("Z9", 36) is None

    def test_invalid_digit_in_binary(self):
        """Test that digit 2 is invalid in base 2."""
        with pytest.raises(InvalidNumberError, match="Invalid digit '2' for base 2"):
            validate_number("102", 2)

    def test_invalid_digit_in_decimal(self):
        """Test that letter A is invalid in base 10."""
        with pytest.raises(InvalidNumberError, match="Invalid digit 'A' for base 10"):
            validate_number("12A", 10)

    def test_invalid_hex_digit_G(self):
        """Test that letter G is invalid in base 16."""
        with pytest.raises(InvalidNumberError, match="Invalid digit 'G' for base 16"):
            validate_number("1G", 16)

    def test_empty_number(self):
        """Test that empty string is invalid."""
        with pytest.raises(InvalidNumberError, match="Number cannot be empty"):
            validate_number("", 10)

    def test_number_with_spaces(self):
        """Test that number with spaces is invalid."""
        with pytest.raises(InvalidNumberError):
            validate_number("1 2 3", 10)

    def test_valid_negative_number(self):
        """Test that negative number is valid."""
        assert validate_number("-123", 10) is None

    def test_valid_fractional_number(self):
        """Test that fractional number is valid."""
        assert validate_number("12.5", 10) is None

    def test_valid_negative_fractional(self):
        """Test that negative fractional number is valid."""
        assert validate_number("-12.5", 10) is None

    def test_fractional_binary(self):
        """Test that fractional binary number is valid."""
        assert validate_number("101.101", 2) is None

    def test_invalid_fractional_binary(self):
        """Test that invalid digit in fractional binary raises error."""
        with pytest.raises(InvalidNumberError, match="Invalid digit '2' for base 2"):
            validate_number("101.201", 2)

    def test_multiple_decimal_points(self):
        """Test that multiple decimal points are invalid."""
        with pytest.raises(InvalidNumberError, match="Multiple decimal points"):
            validate_number("12.34.56", 10)

    def test_negative_sign_in_middle(self):
        """Test that negative sign in middle is invalid."""
        with pytest.raises(InvalidNumberError):
            validate_number("12-34", 10)

    def test_zero_in_all_bases(self):
        """Test that zero is valid in all bases."""
        assert validate_number("0", 2) is None
        assert validate_number("0", 10) is None
        assert validate_number("0", 16) is None
        assert validate_number("0", 36) is None

    def test_plus_sign_prefix(self):
        """Test that plus sign prefix is valid."""
        assert validate_number("+123", 10) is None

    def test_special_characters_invalid(self):
        """Test that special characters are invalid."""
        with pytest.raises(InvalidNumberError):
            validate_number("12@34", 10)
