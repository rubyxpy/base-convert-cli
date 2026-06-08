import pytest
from zero_safe_convert import zero_safe_convert


class TestZeroSafeConvert:
    """Test suite for zero-safe base conversion wrapper."""

    def test_zero_input(self):
        """Test that zero returns '0' in any base."""
        assert zero_safe_convert(0, 2) == '0'
        assert zero_safe_convert(0, 8) == '0'
        assert zero_safe_convert(0, 10) == '0'
        assert zero_safe_convert(0, 16) == '0'
        assert zero_safe_convert(0, 36) == '0'

    def test_positive_numbers(self):
        """Test conversion of positive integers."""
        assert zero_safe_convert(10, 2) == '1010'
        assert zero_safe_convert(255, 16) == 'FF'
        assert zero_safe_convert(100, 8) == '144'
        assert zero_safe_convert(42, 10) == '42'

    def test_negative_numbers(self):
        """Test conversion of negative integers."""
        assert zero_safe_convert(-10, 2) == '-1010'
        assert zero_safe_convert(-255, 16) == '-FF'
        assert zero_safe_convert(-100, 8) == '-144'
        assert zero_safe_convert(-1, 10) == '-1'

    def test_different_bases(self):
        """Test conversion across various bases."""
        # Binary
        assert zero_safe_convert(15, 2) == '1111'
        # Octal
        assert zero_safe_convert(64, 8) == '100'
        # Decimal
        assert zero_safe_convert(123, 10) == '123'
        # Hexadecimal
        assert zero_safe_convert(255, 16) == 'FF'
        # Base 36
        assert zero_safe_convert(35, 36) == 'Z'

    def test_base_boundaries(self):
        """Test minimum and maximum valid bases."""
        # Base 2 (minimum)
        assert zero_safe_convert(5, 2) == '101'
        # Base 36 (maximum)
        assert zero_safe_convert(100, 36) == '2S'

    def test_invalid_base_too_low(self):
        """Test that base < 2 raises ValueError."""
        with pytest.raises(ValueError, match="Base must be between 2 and 36"):
            zero_safe_convert(10, 1)
        with pytest.raises(ValueError, match="Base must be between 2 and 36"):
            zero_safe_convert(10, 0)

    def test_invalid_base_too_high(self):
        """Test that base > 36 raises ValueError."""
        with pytest.raises(ValueError, match="Base must be between 2 and 36"):
            zero_safe_convert(10, 37)
        with pytest.raises(ValueError, match="Base must be between 2 and 36"):
            zero_safe_convert(10, 100)

    def test_large_numbers(self):
        """Test conversion of large integers."""
        assert zero_safe_convert(1000000, 2) == '11110100001001000000'
        assert zero_safe_convert(999999, 16) == 'F423F'
        assert zero_safe_convert(1234567, 36) == 'QGL7'

    def test_single_digit_results(self):
        """Test numbers that convert to single digits."""
        assert zero_safe_convert(1, 2) == '1'
        assert zero_safe_convert(7, 8) == '7'
        assert zero_safe_convert(9, 10) == '9'
        assert zero_safe_convert(15, 16) == 'F'

    def test_powers_of_base(self):
        """Test conversion of powers of the target base."""
        assert zero_safe_convert(8, 2) == '1000'  # 2^3
        assert zero_safe_convert(64, 8) == '100'   # 8^2
        assert zero_safe_convert(256, 16) == '100' # 16^2

    def test_uppercase_output(self):
        """Test that hexadecimal letters are uppercase."""
        assert zero_safe_convert(10, 16) == 'A'
        assert zero_safe_convert(11, 16) == 'B'
        assert zero_safe_convert(15, 16) == 'F'
        assert zero_safe_convert(171, 16) == 'AB'
