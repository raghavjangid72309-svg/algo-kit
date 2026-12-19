"""DP bit counts for 0 through n."""

from __future__ import annotations


def count_bits(n: int) -> list[int]:
    """Return list of set-bit counts for each x in 0..n."""
    if n < 0:
        raise ValueError("n must be non-negative")
    bits = [0] * (n + 1)
    for x in range(1, n + 1):
        bits[x] = bits[x >> 1] + (x & 1)
    return bits
