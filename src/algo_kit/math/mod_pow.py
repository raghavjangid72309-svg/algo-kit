"""Modular exponentiation."""

from __future__ import annotations


def mod_pow(base: int, exp: int, mod: int) -> int:
    """Compute (base**exp) % mod for non-negative exp and mod > 0."""
    if mod <= 0:
        raise ValueError("mod must be positive")
    if exp < 0:
        raise ValueError("exp must be non-negative")
    result = 1 % mod
    cur = base % mod
    while exp > 0:
        if exp & 1:
            result = (result * cur) % mod
        cur = (cur * cur) % mod
        exp >>= 1
    return result
