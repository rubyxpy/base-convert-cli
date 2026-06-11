import pytest
import sys
from io import StringIO
from cli import main, parse_args


class TestParseArgs:
    """Test command line argument parsing."""

    def test_parse_args_basic(self):
        """Test basic argument parsing with all required arguments."""
        args = parse_args(['255', '10', '16'])
        assert args.number == '255'
        assert args.from_base == '10'
        assert args.to_base == '16'

    def test_parse_args_with_precision(self):
        """Test argument parsing with optional precision flag."""
        args = parse_args(['3.14', '10', '2', '--precision', '10'])
        assert args.number == '3.14'
        assert args.from_base == '10'
        assert args.to_base == '2'
        assert args.precision == 10

    def test_parse_args_default_precision(self):
        """Test that default precision is set correctly."""
        args = parse_args(['3.14', '10', '2'])
        assert args.precision == 10

    def test_parse_args_short_precision_flag(self):
        """Test short form of precision flag."""
        args = parse_args(['1.5', '10', '16', '-p', '20'])
        assert args.precision == 20


class TestMain:
    """Test main CLI function."""

    def test_main_integer_conversion(self, capsys):
        """Test integer base conversion."""
        sys.argv = ['cli.py', '255', '10', '16']
        main()
        captured = capsys.readouterr()
        assert 'FF' in captured.out or 'ff' in captured.out

    def test_main_fractional_conversion(self, capsys):
        """Test fractional number conversion."""
        sys.argv = ['cli.py', '0.5', '10', '2']
        main()
        captured = capsys.readouterr()
        assert '0.1' in captured.out or '0.0111111111' in captured.out

    def test_main_negative_conversion(self, capsys):
        """Test negative number conversion."""
        sys.argv = ['cli.py', '-10', '10', '16']
        main()
        captured = capsys.readouterr()
        assert '-' in captured.out
        assert 'A' in captured.out or 'a' in captured.out

    def test_main_binary_to_decimal(self, capsys):
        """Test binary to decimal conversion."""
        sys.argv = ['cli.py', '1010', '2', '10']
        main()
        captured = capsys.readouterr()
        assert '10' in captured.out

    def test_main_hex_to_binary(self, capsys):
        """Test hexadecimal to binary conversion."""
        sys.argv = ['cli.py', 'F', '16', '2']
        main()
        captured = capsys.readouterr()
        assert '1111' in captured.out

    def test_main_with_custom_precision(self, capsys):
        """Test conversion with custom precision setting."""
        sys.argv = ['cli.py', '0.1', '10', '2', '--precision', '5']
        main()
        captured = capsys.readouterr()
        assert '0.' in captured.out

    def test_main_zero_conversion(self, capsys):
        """Test conversion of zero."""
        sys.argv = ['cli.py', '0', '10', '16']
        main()
        captured = capsys.readouterr()
        assert '0' in captured.out

    def test_main_invalid_base_from(self, capsys):
        """Test error handling for invalid from_base."""
        sys.argv = ['cli.py', '123', '1', '10']
        with pytest.raises(SystemExit):
            main()
        captured = capsys.readouterr()
        assert 'error' in captured.err.lower() or 'invalid' in captured.err.lower()

    def test_main_invalid_base_to(self, capsys):
        """Test error handling for invalid to_base."""
        sys.argv = ['cli.py', '123', '10', '37']
        with pytest.raises(SystemExit):
            main()
        captured = capsys.readouterr()
        assert 'error' in captured.err.lower() or 'invalid' in captured.err.lower()

    def test_main_invalid_number_for_base(self, capsys):
        """Test error handling for number invalid in source base."""
        sys.argv = ['cli.py', '129', '2', '10']
        with pytest.raises(SystemExit):
            main()
        captured = capsys.readouterr()
        assert 'error' in captured.err.lower() or 'invalid' in captured.err.lower()

    def test_main_large_number_conversion(self, capsys):
        """Test conversion of large numbers."""
        sys.argv = ['cli.py', '1000000', '10', '16']
        main()
        captured = capsys.readouterr()
        assert captured.out.strip() != ''

    def test_main_base_36_conversion(self, capsys):
        """Test conversion using maximum base (36)."""
        sys.argv = ['cli.py', 'Z', '36', '10']
        main()
        captured = capsys.readouterr()
        assert '35' in captured.out

    def test_main_octal_conversion(self, capsys):
        """Test octal base conversion."""
        sys.argv = ['cli.py', '77', '8', '10']
        main()
        captured = capsys.readouterr()
        assert '63' in captured.out

    def test_main_fractional_with_integer_result(self, capsys):
        """Test fractional input that converts to integer result."""
        sys.argv = ['cli.py', '1.0', '10', '2']
        main()
        captured = capsys.readouterr()
        assert '1' in captured.out

    def test_main_case_insensitive_hex(self, capsys):
        """Test case insensitivity for hexadecimal input."""
        sys.argv = ['cli.py', 'abc', '16', '10']
        main()
        captured = capsys.readouterr()
        assert '2748' in captured.out

    def test_main_leading_zeros(self, capsys):
        """Test handling of leading zeros in input."""
        sys.argv = ['cli.py', '00123', '10', '16']
        main()
        captured = capsys.readouterr()
        output = captured.out.strip().upper()
        assert '7B' in output
