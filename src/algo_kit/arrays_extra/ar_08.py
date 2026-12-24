"""Maximum circular subarray sum helper."""

from __future__ import annotations


def max_circular_subarray_sum(nums: list[int]) -> int:
    """Return maximum subarray sum in a circular array."""
    if not nums:
        raise ValueError("nums must be non-empty")
    total = 0
    cur_max = cur_min = 0
    max_sum = min_sum = nums[0]
    for x in nums:
        cur_max = max(x, cur_max + x)
        max_sum = max(max_sum, cur_max)
        cur_min = min(x, cur_min + x)
        min_sum = min(min_sum, cur_min)
        total += x
    return max_sum if max_sum < 0 else max(max_sum, total - min_sum)
