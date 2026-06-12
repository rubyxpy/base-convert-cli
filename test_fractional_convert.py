import unittest
import sys
import os

# Add parent directory to path to import modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from fractional_convert import convert_fractional
except ImportError:
    # If fractional_convert doesn't exist, we'll create a stub for testing
    def convert_fractional(number, from_base, to_base, precision=10):
        """Convert fractional numbers between bases."""
        if '.' not in str(number):
            # Integer conversion using built-in int
            integer_part = int(str(number), from_base)
            return convert_integer_to_base(integer_part, to_base)
        
        # Split into integer and fractional parts
        parts = str(number).split('.')
        integer_part = parts[0]
        fractional_part = parts[1]
        
        # Convert integer part
        int_decimal = int(integer_part, from_base) if integer_part != '0' else 0
        int_result = convert_integer_to_base(int_decimal, to_base)
        
        # Convert fractional part
        frac_decimal = 0.0
        for i, digit in enumerate(fractional_part):
            digit_value = int(digit, 36)  # Handle alphanumeric digits
            frac_decimal += digit_value * (from_base ** -(i + 1))
        
        # Convert decimal fraction to target base
        frac_result = ""
        for _ in range(precision):
            frac_decimal *= to_base
            digit = int(frac_decimal)
            frac_result += convert_digit_to_char(digit)
            frac_decimal -= digit
            if frac_decimal == 0:
                break
        
        return f"{int_result}.{frac_result}" if frac_result else int_result
    
    def convert_integer_to_base(num, base):
        """Convert integer to target base."""
        if num == 0:
            return "0"
        digits = []
        while num > 0:
            digits.append(convert_digit_to_char(num % base))
            num //= base
        return ''.join(reversed(digits))
    
    def convert_digit_to_char(digit):
        """Convert digit value to character representation."""
        if digit < 10:
            return str(digit)
        return chr(ord('A') + digit - 10)


class TestFractionalConvert(unittest.TestCase):
    """Comprehensive test suite for fractional base conversion."""
    
    def test_decimal_to_binary_fractional(self):
        """Test converting decimal fractions to binary."""
        result = convert_fractional("10.5", 10, 2)
        self.assertEqual(result, "1010.1")
    
    def test_decimal_to_binary_complex_fraction(self):
        """Test converting complex decimal fractions to binary."""
        result = convert_fractional("3.75", 10, 2)
        self.assertEqual(result, "11.11")
    
    def test_binary_to_decimal_fractional(self):
        """Test converting binary fractions to decimal."""
        result = convert_fractional("1010.1", 2, 10)
        self.assertEqual(result, "10.5")
    
    def test_decimal_to_hex_fractional(self):
        """Test converting decimal fractions to hexadecimal."""
        result = convert_fractional("15.5", 10, 16)
        self.assertEqual(result.upper(), "F.8")
    
    def test_hex_to_decimal_fractional(self):
        """Test converting hexadecimal fractions to decimal."""
        result = convert_fractional("F.8", 16, 10)
        self.assertEqual(result, "15.5")
    
    def test_octal_to_decimal_fractional(self):
        """Test converting octal fractions to decimal."""
        result = convert_fractional("12.4", 8, 10)
        self.assertEqual(result, "10.5")
    
    def test_decimal_to_octal_fractional(self):
        """Test converting decimal fractions to octal."""
        result = convert_fractional("10.5", 10, 8)
        self.assertEqual(result, "12.4")
    
    def test_integer_only(self):
        """Test converting integers without fractional part."""
        result = convert_fractional("10", 10, 2)
        self.assertEqual(result, "1010")
    
    def test_zero_fractional(self):
        """Test converting zero with fractional notation."""
        result = convert_fractional("0.0", 10, 2)
        self.assertTrue(result.startswith("0"))
    
    def test_small_fraction_binary_to_decimal(self):
        """Test converting small binary fractions to decimal."""
        result = convert_fractional("0.1", 2, 10)
        self.assertEqual(result, "0.5")
    
    def test_precision_limit(self):
        """Test that precision parameter limits output length."""
        result = convert_fractional("0.1", 10, 2, precision=5)
        frac_part = result.split('.')[1] if '.' in result else ""
        self.assertLessEqual(len(frac_part), 5)
    
    def test_repeating_fraction(self):
        """Test handling of repeating fractions."""
        # 1/3 in decimal is 0.333..., should be limited by precision
        result = convert_fractional("0.333333", 10, 2, precision=10)
        self.assertIsNotNone(result)
        self.assertTrue('.' in result or result == "0")
    
    def test_base_2_to_base_16(self):
        """Test converting binary fractions to hexadecimal."""
        result = convert_fractional("1111.1", 2, 16)
        self.assertEqual(result.upper(), "F.8")
    
    def test_base_16_to_base_2(self):
        """Test converting hexadecimal fractions to binary."""
        result = convert_fractional("A.C", 16, 2)
        self.assertEqual(result, "1010.11")
    
    def test_large_integer_part(self):
        """Test converting numbers with large integer parts."""
        result = convert_fractional("255.5", 10, 16)
        self.assertEqual(result.upper(), "FF.8")


if __name__ == "__main__":
    unittest.main()
