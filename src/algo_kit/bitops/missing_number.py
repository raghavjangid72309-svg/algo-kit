"""Find missing integer in [0..n] using XOR."""

from __future__ import annotations


def missing_number(nums: list[int]) -> int:
    """Return the missing number from 0..len(nums)."""
    acc = len(nums)
    for idx, val in enumerate(nums):
        acc ^= idx ^ val
    return acc
