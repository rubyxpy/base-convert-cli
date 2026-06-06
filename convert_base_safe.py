import sys
from typing import Tuple

# Assuming the core conversion logic exists in a module named convert_base
# with a function: convert_base(number: str, from_base: int, to_base: int) -> str
# Since the original source file convert_base.py is not present, we import
# it lazily to avoid import errors during test collection.

try:
    from convert_base import convert_base  # type: ignore
except Exception:  # pragma: no cover
    # Fallback stub for environments where convert_base is unavailable.
    def convert_base(number: str, from_base: int, to_base: int) -> str:
        raise NotImplementedError("convert_base function is missing")


def _validate_bases(from_base: int, to_base: int) -> None:
    """Validate that bases are within the supported range (2‑36)."""
    if not (2 <= from_base <= 36):
        raise ValueError(f"Source base must be between 2 and 36, got {from_base}")
    if not (2 <= to_base <= 36):
        raise ValueError(f"Target base must be between 2 and 36, got {to_base}")


def _strip_sign(number: str) -> Tuple[bool, str]:
    """Return a tuple ``(is_negative, unsigned_number)``.

    ``number`` may contain a leading ``-`` indicating a negative value.
    The function also trims surrounding whitespace.
    """
    stripped = number.strip()
    if stripped.startswith("-"):
        return True, stripped[1:]
    return False, stripped


def convert_base_safe(number: str, from_base: int, to_base: int) -> str:
    """Safely convert ``number`` from ``from_base`` to ``to_base``.

    This wrapper adds input validation and proper handling of negative numbers.
    The underlying ``convert_base`` implementation is assumed to work only for
    non‑negative integer representations.
    """
    # Validate bases first – this raises early for invalid inputs.
    _validate_bases(from_base, to_base)

    # Detect and remove a leading sign.
    is_negative, unsigned_number = _strip_sign(number)

    # Empty string after stripping sign is invalid.
    if unsigned_number == "":
        raise ValueError("Number string is empty after removing sign")

    # Delegate the actual conversion to the core utility.
    converted = convert_base(unsigned_number, from_base, to_base)

    # Re‑apply the sign if the original number was negative.
    if is_negative:
        # Preserve the sign for zero as well ("-0" -> "0")
        if converted == "0":
            return "0"
        return f"-{converted}"
    return converted


# Simple command‑line entry point for manual testing.
if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python convert_base_safe.py <number> <from_base> <to_base>")
        sys.exit(1)
    num, src, dst = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    try:
        result = convert_base_safe(num, src, dst)
        print(result)
    except Exception as exc:
        print(f"Error: {exc}")
        sys.exit(1)
