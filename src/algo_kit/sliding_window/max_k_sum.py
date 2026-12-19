"""Fixed-size sliding window maximum sum."""

from __future__ import annotations


def max_window_sum(nums: list[int], k: int) -> int:
    """Return max sum of any contiguous subarray of length k."""
    if k <= 0 or k > len(nums):
        raise ValueError("k must be in 1..len(nums)")
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        if window > best:
            best = window
    return best
