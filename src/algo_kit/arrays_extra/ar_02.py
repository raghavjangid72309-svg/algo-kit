"""Prefix maximum array helper."""

from __future__ import annotations


def prefix_max(nums: list[int]) -> list[int]:
    """Return running maximums for each index."""
    if not nums:
        return []
    out = [nums[0]]
    for x in nums[1:]:
        out.append(max(out[-1], x))
    return out
