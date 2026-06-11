import pytest
import sys
from io import StringIO
from cli import main, parse_args


class TestParseArgs:
    """Test argument parsing functionality."""

    def test_parse_args_basic_conversion(self):
        """Test basic argument parsing for conversion."""
        args = parse_args(['255', '10', '16'])
        assert args.number == '255'
        assert args.from_base == '10'
        assert args.to_base == '16'

    def test_parse_args_with_help(self):
        """Test that help argument is recognized."""
        with pytest.raises(SystemExit):
            parse_args(['--help'])

    def test_parse_args_missing_arguments(self):
        """Test error handling for missing arguments."""
        with pytest.raises(SystemExit):
            parse_args(['255', '10'])

    def test_parse_args_empty(self):
        """Test error handling for no arguments."""
        with pytest.raises(SystemExit):
            parse_args([])


class TestMainFunction:
    """Test main CLI function execution."""

    def test_main_decimal_to_hex(self, monkeypatch, capsys):
        """Test converting decimal to hexadecimal."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', '255', '10', '16'])
        main()
        captured = capsys.readouterr()
        assert 'FF' in captured.out or 'ff' in captured.out

    def test_main_hex_to_decimal(self, monkeypatch, capsys):
        """Test converting hexadecimal to decimal."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', 'FF', '16', '10'])
        main()
        captured = capsys.readouterr()
        assert '255' in captured.out

    def test_main_binary_to_decimal(self, monkeypatch, capsys):
        """Test converting binary to decimal."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', '1010', '2', '10'])
        main()
        captured = capsys.readouterr()
        assert '10' in captured.out

    def test_main_decimal_to_binary(self, monkeypatch, capsys):
        """Test converting decimal to binary."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', '10', '10', '2'])
        main()
        captured = capsys.readouterr()
        assert '1010' in captured.out

    def test_main_octal_to_decimal(self, monkeypatch, capsys):
        """Test converting octal to decimal."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', '77', '8', '10'])
        main()
        captured = capsys.readouterr()
        assert '63' in captured.out

    def test_main_decimal_to_octal(self, monkeypatch, capsys):
        """Test converting decimal to octal."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', '63', '10', '8'])
        main()
        captured = capsys.readouterr()
        assert '77' in captured.out

    def test_main_zero_conversion(self, monkeypatch, capsys):
        """Test converting zero between bases."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', '0', '10', '16'])
        main()
        captured = capsys.readouterr()
        assert '0' in captured.out

    def test_main_negative_number(self, monkeypatch, capsys):
        """Test converting negative numbers."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', '-10', '10', '16'])
        main()
        captured = capsys.readouterr()
        assert '-' in captured.out and ('A' in captured.out or 'a' in captured.out)

    def test_main_fractional_number(self, monkeypatch, capsys):
        """Test converting fractional numbers."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', '10.5', '10', '2'])
        main()
        captured = capsys.readouterr()
        assert '1010' in captured.out and '.' in captured.out

    def test_main_invalid_base(self, monkeypatch, capsys):
        """Test error handling for invalid base."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', '10', '1', '10'])
        with pytest.raises(SystemExit):
            main()

    def test_main_invalid_base_too_large(self, monkeypatch, capsys):
        """Test error handling for base too large."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', '10', '10', '37'])
        with pytest.raises(SystemExit):
            main()

    def test_main_invalid_number_for_base(self, monkeypatch, capsys):
        """Test error handling for invalid number in given base."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', 'G', '16', '10'])
        with pytest.raises(SystemExit):
            main()

    def test_main_base_36_conversion(self, monkeypatch, capsys):
        """Test converting to base 36."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', '100', '10', '36'])
        main()
        captured = capsys.readouterr()
        assert len(captured.out.strip()) > 0

    def test_main_case_insensitive_hex(self, monkeypatch, capsys):
        """Test that hex input is case insensitive."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', 'ff', '16', '10'])
        main()
        captured = capsys.readouterr()
        assert '255' in captured.out

    def test_main_large_number(self, monkeypatch, capsys):
        """Test converting large numbers."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', '1000000', '10', '16'])
        main()
        captured = capsys.readouterr()
        assert len(captured.out.strip()) > 0


class TestEdgeCases:
    """Test edge cases and boundary conditions."""

    def test_same_base_conversion(self, monkeypatch, capsys):
        """Test converting a number to the same base."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', '123', '10', '10'])
        main()
        captured = capsys.readouterr()
        assert '123' in captured.out

    def test_base_2_to_base_2(self, monkeypatch, capsys):
        """Test binary to binary conversion."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', '1010', '2', '2'])
        main()
        captured = capsys.readouterr()
        assert '1010' in captured.out

    def test_single_digit_conversion(self, monkeypatch, capsys):
        """Test converting single digit numbers."""
        monkeypatch.setattr(sys, 'argv', ['cli.py', '5', '10', '2'])
        main()
        captured = capsys.readouterr()
        assert '101' in captured.out
