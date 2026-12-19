"""Minimum length subarray with sum >= target."""

from __future__ import annotations


def min_subarray_len(target: int, nums: list[int]) -> int:
    """Return minimal length of contiguous subarray with sum >= target, or 0."""
    left = total = 0
    best = len(nums) + 1
    for right, val in enumerate(nums):
        total += val
        while total >= target:
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return 0 if best == len(nums) + 1 else best
