"""Power-of-two bit check."""

from __future__ import annotations


def is_power_of_two(n: int) -> bool:
    """Return True if n is a positive power of two."""
    return n > 0 and (n & (n - 1)) == 0
