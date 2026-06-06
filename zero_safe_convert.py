"""zero_safe_convert.py

Utility wrapper that ensures correct handling of the value ``0`` during base
conversion. The existing ``convert_base_safe.safe_convert`` module performs
validation and conversion but historically returned an empty string for an
input representing zero, which caused downstream failures. This wrapper
intercepts the zero case and returns the canonical string ``"0"`` before
delegating to the safe conversion implementation.

The function mirrors the signature of ``convert_base_safe.safe_convert`` so it
can be used as a drop‑in replacement.
"""

from typing import Any

# Import the existing safe conversion function. It is assumed to be defined in
# ``convert_base_safe.py`` and exposed as ``safe_convert``.
from convert_base_safe import safe_convert


def zero_safe_convert(
    num_str: str,
    from_base: int,
    to_base: int,
    **kwargs: Any,
) -> str:
    """Convert ``num_str`` from ``from_base`` to ``to_base`` handling zero.

    Parameters
    ----------
    num_str : str
        The number to convert. It may include a leading ``+`` or ``-`` sign.
    from_base : int
        Base of the input number (2‑36).
    to_base : int
        Desired output base (2‑36).
    **kwargs : Any
        Additional keyword arguments forwarded to ``safe_convert`` (e.g.
        ``validate`` flags).

    Returns
    -------
    str
        The converted number as a string. If the input represents zero a
        literal ``"0"`` is returned regardless of sign.
    """
    # Normalise the input: strip whitespace and any leading sign.
    stripped = num_str.strip()
    if not stripped:
        raise ValueError("Input number string is empty")

    # Detect sign and the absolute value part.
    sign = ''
    if stripped[0] in ('+', '-'):
        sign = stripped[0]
        abs_part = stripped[1:]
    else:
        abs_part = stripped

    # If the absolute part is zero (allow leading zeros), treat it as zero.
    # ``int(..., base)`` will raise if the string contains invalid digits, but we
    # only care about the zero case here.
    try:
        if int(abs_part, from_base) == 0:
            # Zero is sign‑agnostic; return the canonical representation.
            return "0"
    except ValueError:
        # Propagate the original validation error from the safe conversion.
        pass

    # For non‑zero values delegate to the existing safe conversion.
    return safe_convert(num_str, from_base, to_base, **kwargs)


__all__ = ["zero_safe_convert"]