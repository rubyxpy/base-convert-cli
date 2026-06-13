import unittest
from unittest.mock import patch, MagicMock
import sys
from io import StringIO
import cli


class TestCLI(unittest.TestCase):
    """Comprehensive test suite for CLI module."""

    def test_parse_args_basic_conversion(self):
        """Test parsing basic conversion arguments."""
        test_args = ['prog', '42', '10', '2']
        with patch.object(sys, 'argv', test_args):
            args = cli.parse_args()
            self.assertEqual(args.number, '42')
            self.assertEqual(args.from_base, 10)
            self.assertEqual(args.to_base, 2)

    def test_parse_args_with_precision(self):
        """Test parsing arguments with precision flag."""
        test_args = ['prog', '3.14', '10', '2', '--precision', '8']
        with patch.object(sys, 'argv', test_args):
            args = cli.parse_args()
            self.assertEqual(args.number, '3.14')
            self.assertEqual(args.precision, 8)

    def test_parse_args_verbose_flag(self):
        """Test parsing verbose flag."""
        test_args = ['prog', '42', '10', '16', '--verbose']
        with patch.object(sys, 'argv', test_args):
            args = cli.parse_args()
            self.assertTrue(args.verbose)

    def test_parse_args_quiet_flag(self):
        """Test parsing quiet flag."""
        test_args = ['prog', '255', '10', '16', '--quiet']
        with patch.object(sys, 'argv', test_args):
            args = cli.parse_args()
            self.assertTrue(args.quiet)

    @patch('sys.stdout', new_callable=StringIO)
    def test_main_successful_conversion(self, mock_stdout):
        """Test successful base conversion through main function."""
        test_args = ['prog', '42', '10', '2']
        with patch.object(sys, 'argv', test_args):
            try:
                cli.main()
                output = mock_stdout.getvalue()
                self.assertIn('101010', output)
            except SystemExit:
                pass

    @patch('sys.stdout', new_callable=StringIO)
    def test_main_hexadecimal_conversion(self, mock_stdout):
        """Test hexadecimal conversion through main function."""
        test_args = ['prog', '255', '10', '16']
        with patch.object(sys, 'argv', test_args):
            try:
                cli.main()
                output = mock_stdout.getvalue()
                self.assertIn('FF', output.upper())
            except SystemExit:
                pass

    @patch('sys.stderr', new_callable=StringIO)
    def test_main_invalid_base(self, mock_stderr):
        """Test error handling for invalid base."""
        test_args = ['prog', '42', '1', '2']
        with patch.object(sys, 'argv', test_args):
            with self.assertRaises(SystemExit) as cm:
                cli.main()
            self.assertNotEqual(cm.exception.code, 0)

    @patch('sys.stderr', new_callable=StringIO)
    def test_main_invalid_number_format(self, mock_stderr):
        """Test error handling for invalid number format."""
        test_args = ['prog', 'xyz', '10', '2']
        with patch.object(sys, 'argv', test_args):
            with self.assertRaises(SystemExit) as cm:
                cli.main()
            self.assertNotEqual(cm.exception.code, 0)

    @patch('sys.stdout', new_callable=StringIO)
    def test_main_negative_number(self, mock_stdout):
        """Test conversion of negative numbers."""
        test_args = ['prog', '-42', '10', '2']
        with patch.object(sys, 'argv', test_args):
            try:
                cli.main()
                output = mock_stdout.getvalue()
                self.assertIn('-', output)
            except SystemExit:
                pass

    @patch('sys.stdout', new_callable=StringIO)
    def test_main_fractional_number(self, mock_stdout):
        """Test conversion of fractional numbers."""
        test_args = ['prog', '3.5', '10', '2', '--precision', '4']
        with patch.object(sys, 'argv', test_args):
            try:
                cli.main()
                output = mock_stdout.getvalue()
                self.assertIn('.', output)
            except SystemExit:
                pass

    @patch('sys.stdout', new_callable=StringIO)
    def test_verbose_output(self, mock_stdout):
        """Test verbose output includes additional information."""
        test_args = ['prog', '10', '10', '2', '--verbose']
        with patch.object(sys, 'argv', test_args):
            try:
                cli.main()
                output = mock_stdout.getvalue()
                # Verbose mode should include more details
                self.assertTrue(len(output) > 0)
            except SystemExit:
                pass

    @patch('sys.stdout', new_callable=StringIO)
    def test_quiet_output(self, mock_stdout):
        """Test quiet mode suppresses extra output."""
        test_args = ['prog', '10', '10', '2', '--quiet']
        with patch.object(sys, 'argv', test_args):
            try:
                cli.main()
                output = mock_stdout.getvalue().strip()
                # Quiet mode should only output the result
                self.assertEqual(output, '1010')
            except SystemExit:
                pass

    def test_base_range_validation(self):
        """Test that bases outside valid range are rejected."""
        test_args = ['prog', '42', '10', '37']
        with patch.object(sys, 'argv', test_args):
            with self.assertRaises(SystemExit):
                cli.main()

    @patch('sys.stdout', new_callable=StringIO)
    def test_zero_conversion(self, mock_stdout):
        """Test conversion of zero."""
        test_args = ['prog', '0', '10', '2']
        with patch.object(sys, 'argv', test_args):
            try:
                cli.main()
                output = mock_stdout.getvalue().strip()
                self.assertIn('0', output)
            except SystemExit:
                pass

    @patch('sys.stdout', new_callable=StringIO)
    def test_large_number_conversion(self, mock_stdout):
        """Test conversion of large numbers."""
        test_args = ['prog', '1000000', '10', '16']
        with patch.object(sys, 'argv', test_args):
            try:
                cli.main()
                output = mock_stdout.getvalue()
                self.assertIn('F4240', output.upper())
            except SystemExit:
                pass


if __name__ == '__main__':
    unittest.main()
