"""Trailing zeroes in n!."""

from __future__ import annotations


def trailing_zeros(n: int) -> int:
    """Return number of trailing zeroes in n!."""
    if n < 0:
        raise ValueError("n must be non-negative")
    count = 0
    while n >= 5:
        n //= 5
        count += n
    return count
