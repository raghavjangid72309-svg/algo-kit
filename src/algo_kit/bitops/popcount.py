"""Hamming weight (set bit count)."""

from __future__ import annotations


def hamming_weight(n: int) -> int:
    """Return the number of 1 bits in a non-negative integer."""
    if n < 0:
        raise ValueError("n must be non-negative")
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count
