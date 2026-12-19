"""Euclidean GCD."""

from __future__ import annotations


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of a and b."""
    a, b = abs(a), abs(b)
    if b == 0:
        return a
    return gcd(b, a % b)
