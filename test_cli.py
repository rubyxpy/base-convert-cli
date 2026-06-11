import unittest
from unittest.mock import patch
import sys
from io import StringIO
import cli


class TestCLI(unittest.TestCase):
    """Comprehensive test suite for CLI module."""

    def test_main_with_valid_decimal_to_binary(self):
        """Test basic decimal to binary conversion via CLI."""
        test_args = ['cli.py', '42', '10', '2']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output, '101010')

    def test_main_with_valid_binary_to_decimal(self):
        """Test binary to decimal conversion via CLI."""
        test_args = ['cli.py', '1010', '2', '10']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output, '10')

    def test_main_with_valid_hex_to_decimal(self):
        """Test hexadecimal to decimal conversion via CLI."""
        test_args = ['cli.py', 'FF', '16', '10']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output, '255')

    def test_main_with_insufficient_arguments(self):
        """Test CLI with insufficient arguments."""
        test_args = ['cli.py', '42', '10']
        with patch.object(sys, 'argv', test_args):
            with self.assertRaises(SystemExit):
                cli.main()

    def test_main_with_invalid_source_base(self):
        """Test CLI with invalid source base."""
        test_args = ['cli.py', '42', '1', '10']
        with patch.object(sys, 'argv', test_args):
            with self.assertRaises((ValueError, SystemExit)):
                cli.main()

    def test_main_with_invalid_target_base(self):
        """Test CLI with invalid target base."""
        test_args = ['cli.py', '42', '10', '37']
        with patch.object(sys, 'argv', test_args):
            with self.assertRaises((ValueError, SystemExit)):
                cli.main()

    def test_main_with_negative_number(self):
        """Test CLI with negative number conversion."""
        test_args = ['cli.py', '-42', '10', '2']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertTrue(output.startswith('-'))

    def test_main_with_fractional_number(self):
        """Test CLI with fractional number conversion."""
        test_args = ['cli.py', '10.5', '10', '2']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertIn('.', output)

    def test_main_with_zero(self):
        """Test CLI with zero conversion."""
        test_args = ['cli.py', '0', '10', '2']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output, '0')

    def test_main_with_base_36(self):
        """Test CLI with base 36 conversion."""
        test_args = ['cli.py', 'Z', '36', '10']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output, '35')

    def test_main_with_same_source_and_target_base(self):
        """Test CLI when source and target base are the same."""
        test_args = ['cli.py', '123', '10', '10']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output, '123')

    def test_main_with_invalid_digit_for_base(self):
        """Test CLI with digit invalid for given base."""
        test_args = ['cli.py', '123', '2', '10']
        with patch.object(sys, 'argv', test_args):
            with self.assertRaises((ValueError, SystemExit)):
                cli.main()

    def test_main_with_octal_conversion(self):
        """Test CLI with octal conversion."""
        test_args = ['cli.py', '77', '8', '10']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output, '63')

    def test_main_with_large_number(self):
        """Test CLI with large number conversion."""
        test_args = ['cli.py', '1000000', '10', '16']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output.upper(), 'F4240')

    def test_main_with_lowercase_hex(self):
        """Test CLI with lowercase hexadecimal input."""
        test_args = ['cli.py', 'abc', '16', '10']
        with patch.object(sys, 'argv', test_args):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                cli.main()
                output = fake_out.getvalue().strip()
                self.assertEqual(output, '2748')


if __name__ == '__main__':
    unittest.main()
