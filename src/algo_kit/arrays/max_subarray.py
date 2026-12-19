"""Maximum subarray sum (Kadane's algorithm)."""

from __future__ import annotations


def max_subarray_sum(nums: list[int]) -> int:
    """Return the maximum non-empty contiguous subarray sum."""
    if not nums:
        raise ValueError("nums must be non-empty")
    current = best = nums[0]
    for value in nums[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best
