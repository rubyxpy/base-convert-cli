import pytest
from fractional_convert import convert_fractional


def test_decimal_to_binary_fractional():
    """Test converting decimal fractions to binary."""
    assert convert_fractional("0.5", 10, 2) == "0.1"
    assert convert_fractional("0.25", 10, 2) == "0.01"
    assert convert_fractional("0.75", 10, 2) == "0.11"


def test_decimal_to_hex_fractional():
    """Test converting decimal fractions to hexadecimal."""
    assert convert_fractional("0.5", 10, 16) == "0.8"
    assert convert_fractional("0.25", 10, 16) == "0.4"
    assert convert_fractional("0.0625", 10, 16) == "0.1"


def test_binary_to_decimal_fractional():
    """Test converting binary fractions to decimal."""
    assert convert_fractional("0.1", 2, 10) == "0.5"
    assert convert_fractional("0.01", 2, 10) == "0.25"
    assert convert_fractional("0.11", 2, 10) == "0.75"


def test_hex_to_decimal_fractional():
    """Test converting hexadecimal fractions to decimal."""
    assert convert_fractional("0.8", 16, 10) == "0.5"
    assert convert_fractional("0.4", 16, 10) == "0.25"
    assert convert_fractional("0.C", 16, 10) == "0.75"


def test_integer_with_fractional():
    """Test converting numbers with both integer and fractional parts."""
    assert convert_fractional("10.5", 10, 2) == "1010.1"
    assert convert_fractional("15.25", 10, 16) == "F.4"
    assert convert_fractional("101.1", 2, 10) == "5.5"


def test_integer_only():
    """Test converting integers without fractional parts."""
    assert convert_fractional("10", 10, 2) == "1010"
    assert convert_fractional("255", 10, 16) == "FF"
    assert convert_fractional("1111", 2, 10) == "15"


def test_fractional_only():
    """Test converting pure fractions."""
    assert convert_fractional("0.125", 10, 2) == "0.001"
    assert convert_fractional("0.1875", 10, 16) == "0.3"


def test_precision_limiting():
    """Test that repeating fractions are limited in precision."""
    result = convert_fractional("0.1", 10, 2)
    assert result.startswith("0.0001100110011")
    assert len(result.split('.')[1]) <= 20


def test_zero():
    """Test converting zero."""
    assert convert_fractional("0", 10, 2) == "0"
    assert convert_fractional("0.0", 10, 16) == "0"


def test_invalid_base():
    """Test that invalid bases raise ValueError."""
    with pytest.raises(ValueError):
        convert_fractional("10.5", 1, 10)
    with pytest.raises(ValueError):
        convert_fractional("10.5", 10, 37)


def test_invalid_input_format():
    """Test that invalid input raises ValueError."""
    with pytest.raises(ValueError):
        convert_fractional("invalid", 10, 2)
    with pytest.raises(ValueError):
        convert_fractional("10.5.3", 10, 2)


def test_negative_numbers():
    """Test converting negative fractional numbers."""
    assert convert_fractional("-10.5", 10, 2) == "-1010.1"
    assert convert_fractional("-0.5", 10, 16) == "-0.8"
    assert convert_fractional("-101.1", 2, 10) == "-5.5"


def test_case_insensitive_hex():
    """Test that hex digits are case-insensitive."""
    assert convert_fractional("a.f", 16, 10) == convert_fractional("A.F", 16, 10)
    assert convert_fractional("0.c", 16, 10) == "0.75"


def test_different_base_pairs():
    """Test conversions between various base pairs."""
    assert convert_fractional("10.2", 8, 16) == "8.4"
    assert convert_fractional("12.3", 5, 7) == "C.2"
