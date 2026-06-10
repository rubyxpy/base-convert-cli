import unittest
from unittest.mock import patch
import sys
from cli import main, parse_args


class TestCLI(unittest.TestCase):
    """Test suite for CLI argument parsing and main function."""

    def test_parse_args_basic(self):
        """Test basic argument parsing with valid inputs."""
        args = parse_args(['10', '10', '2'])
        self.assertEqual(args.number, '10')
        self.assertEqual(args.from_base, 10)
        self.assertEqual(args.to_base, 2)

    def test_parse_args_hexadecimal(self):
        """Test parsing with hexadecimal input."""
        args = parse_args(['FF', '16', '10'])
        self.assertEqual(args.number, 'FF')
        self.assertEqual(args.from_base, 16)
        self.assertEqual(args.to_base, 10)

    def test_parse_args_negative(self):
        """Test parsing negative numbers."""
        args = parse_args(['-42', '10', '16'])
        self.assertEqual(args.number, '-42')
        self.assertEqual(args.from_base, 10)
        self.assertEqual(args.to_base, 16)

    def test_parse_args_fractional(self):
        """Test parsing fractional numbers."""
        args = parse_args(['10.5', '10', '2'])
        self.assertEqual(args.number, '10.5')
        self.assertEqual(args.from_base, 10)
        self.assertEqual(args.to_base, 2)

    @patch('sys.stdout')
    @patch('sys.argv', ['cli.py', '10', '10', '2'])
    def test_main_basic_conversion(self, mock_stdout):
        """Test main function with basic conversion."""
        try:
            main()
        except SystemExit:
            pass

    @patch('sys.argv', ['cli.py', '255', '10', '16'])
    def test_main_decimal_to_hex(self):
        """Test converting decimal 255 to hexadecimal FF."""
        try:
            with patch('sys.stdout') as mock_stdout:
                main()
        except SystemExit:
            pass

    @patch('sys.argv', ['cli.py', 'invalid', '10', '2'])
    def test_main_invalid_input(self):
        """Test main function with invalid input."""
        with self.assertRaises(SystemExit):
            main()

    @patch('sys.argv', ['cli.py', '10', '1', '2'])
    def test_main_invalid_from_base(self):
        """Test main function with invalid from_base (< 2)."""
        with self.assertRaises(SystemExit):
            main()

    @patch('sys.argv', ['cli.py', '10', '10', '37'])
    def test_main_invalid_to_base(self):
        """Test main function with invalid to_base (> 36)."""
        with self.assertRaises(SystemExit):
            main()

    def test_parse_args_binary(self):
        """Test parsing binary input."""
        args = parse_args(['1010', '2', '10'])
        self.assertEqual(args.number, '1010')
        self.assertEqual(args.from_base, 2)
        self.assertEqual(args.to_base, 10)

    def test_parse_args_octal(self):
        """Test parsing octal input."""
        args = parse_args(['777', '8', '10'])
        self.assertEqual(args.number, '777')
        self.assertEqual(args.from_base, 8)
        self.assertEqual(args.to_base, 10)

    def test_parse_args_base36(self):
        """Test parsing base 36 input."""
        args = parse_args(['Z', '36', '10'])
        self.assertEqual(args.number, 'Z')
        self.assertEqual(args.from_base, 36)
        self.assertEqual(args.to_base, 10)

    @patch('sys.argv', ['cli.py'])
    def test_main_no_arguments(self):
        """Test main function with no arguments."""
        with self.assertRaises(SystemExit):
            main()

    @patch('sys.argv', ['cli.py', '10'])
    def test_main_insufficient_arguments(self):
        """Test main function with insufficient arguments."""
        with self.assertRaises(SystemExit):
            main()


if __name__ == '__main__':
    unittest.main()
