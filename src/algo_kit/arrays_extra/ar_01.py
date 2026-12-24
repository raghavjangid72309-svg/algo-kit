"""Kadane's maximum subarray sum helper."""

from __future__ import annotations


def max_subarray_sum(nums: list[int]) -> int:
    """Return the maximum non-empty contiguous subarray sum in O(n) time."""
    if not nums:
        raise ValueError("nums must be non-empty")
    current = best = nums[0]
    for x in nums[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best
