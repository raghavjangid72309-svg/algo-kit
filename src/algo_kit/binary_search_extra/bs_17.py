"""Split array into k non-empty subarrays minimizing max sum."""

from __future__ import annotations


def split_array_min_max_sum(nums: list[int], k: int) -> int:
    """Return minimum possible largest subarray sum across k splits."""
    if not nums or k <= 0 or k > len(nums):
        raise ValueError("invalid nums or k")
    lo, hi = max(nums), sum(nums)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        pieces = 1
        cur = 0
        for x in nums:
            if cur + x > mid:
                pieces += 1
                cur = x
            else:
                cur += x
        if pieces <= k:
            hi = mid
        else:
            lo = mid + 1
    return lo
