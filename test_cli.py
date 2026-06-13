import unittest
from unittest.mock import patch
import sys
from io import StringIO
import cli


class TestCLI(unittest.TestCase):
    """Comprehensive test suite for CLI module."""

    def test_parse_args_basic_conversion(self):
        """Test basic argument parsing for base conversion."""
        test_args = ['cli.py', '42', '10', '2']
        with patch.object(sys, 'argv', test_args):
            args = cli.parse_args()
            self.assertEqual(args.number, '42')
            self.assertEqual(args.from_base, 10)
            self.assertEqual(args.to_base, 2)

    def test_parse_args_with_precision(self):
        """Test argument parsing with precision flag."""
        test_args = ['cli.py', '3.14', '10', '2', '--precision', '8']
        with patch.object(sys, 'argv', test_args):
            args = cli.parse_args()
            self.assertEqual(args.number, '3.14')
            self.assertEqual(args.precision, 8)

    def test_main_valid_integer_conversion(self):
        """Test main function with valid integer conversion."""
        test_args = ['cli.py', '10', '10', '2']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output, '1010')

    def test_main_valid_hex_to_decimal(self):
        """Test main function with hex to decimal conversion."""
        test_args = ['cli.py', 'FF', '16', '10']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output, '255')

    def test_main_valid_fractional_conversion(self):
        """Test main function with fractional number conversion."""
        test_args = ['cli.py', '0.5', '10', '2', '--precision', '4']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertIn('0.1', output)

    def test_main_negative_number_conversion(self):
        """Test main function with negative number conversion."""
        test_args = ['cli.py', '-10', '10', '2']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output, '-1010')

    def test_main_invalid_base_too_small(self):
        """Test main function with invalid base (too small)."""
        test_args = ['cli.py', '10', '1', '10']
        with patch.object(sys, 'argv', test_args):
            with self.assertRaises(SystemExit):
                cli.main()

    def test_main_invalid_base_too_large(self):
        """Test main function with invalid base (too large)."""
        test_args = ['cli.py', '10', '10', '37']
        with patch.object(sys, 'argv', test_args):
            with self.assertRaises(SystemExit):
                cli.main()

    def test_main_invalid_digit_for_base(self):
        """Test main function with invalid digit for given base."""
        test_args = ['cli.py', '9', '8', '10']
        with patch.object(sys, 'argv', test_args):
            with self.assertRaises(SystemExit):
                cli.main()

    def test_main_empty_number(self):
        """Test main function with empty number string."""
        test_args = ['cli.py', '', '10', '2']
        with patch.object(sys, 'argv', test_args):
            with self.assertRaises(SystemExit):
                cli.main()

    def test_main_zero_conversion(self):
        """Test main function with zero conversion."""
        test_args = ['cli.py', '0', '10', '2']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output, '0')

    def test_main_binary_to_hex(self):
        """Test main function with binary to hexadecimal conversion."""
        test_args = ['cli.py', '11111111', '2', '16']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output.upper(), 'FF')

    def test_main_octal_to_decimal(self):
        """Test main function with octal to decimal conversion."""
        test_args = ['cli.py', '77', '8', '10']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output, '63')

    def test_main_case_insensitive_hex_input(self):
        """Test main function with lowercase hex input."""
        test_args = ['cli.py', 'abc', '16', '10']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output, '2748')

    def test_main_large_number_conversion(self):
        """Test main function with large number conversion."""
        test_args = ['cli.py', '123456789', '10', '16']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output.upper(), '75BCD15')

    def test_parse_args_default_precision(self):
        """Test that precision has correct default value."""
        test_args = ['cli.py', '1.5', '10', '2']
        with patch.object(sys, 'argv', test_args):
            args = cli.parse_args()
            self.assertEqual(args.precision, 10)


if __name__ == '__main__':
    unittest.main()
