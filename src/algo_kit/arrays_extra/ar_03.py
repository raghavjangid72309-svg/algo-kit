"""Suffix maximum array helper."""

from __future__ import annotations


def suffix_max(nums: list[int]) -> list[int]:
    """Return suffix maximums for each index."""
    n = len(nums)
    if n == 0:
        return []
    out = [0] * n
    out[-1] = nums[-1]
    for i in range(n - 2, -1, -1):
        out[i] = max(out[i + 1], nums[i])
    return out
