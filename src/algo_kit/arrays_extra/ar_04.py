"""Equilibrium index finder."""

from __future__ import annotations


def equilibrium_index(nums: list[int]) -> int:
    """Return first index where left sum equals right sum, or -1."""
    total = sum(nums)
    left = 0
    for i, x in enumerate(nums):
        if left == total - left - x:
            return i
        left += x
    return -1
