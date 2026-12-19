"""Exponentiation by squaring."""

from __future__ import annotations


def fast_power(base: float, exp: int) -> float:
    """Compute base**exp in O(log |exp|) time."""
    if exp == 0:
        return 1.0
    if exp < 0:
        return 1.0 / fast_power(base, -exp)
    half = fast_power(base, exp // 2)
    if exp % 2 == 0:
        return half * half
    return half * half * base
