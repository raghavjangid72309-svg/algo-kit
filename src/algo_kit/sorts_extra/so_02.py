"""LSD radix sort for non-negative integers."""

from __future__ import annotations


def radix_sort_non_negative(nums: list[int]) -> list[int]:
    """Return a new sorted list for non-negative integers."""
    if not nums:
        return []
    if any(x < 0 for x in nums):
        raise ValueError("nums must be non-negative")
    arr = list(nums)
    max_val = max(arr)
    exp = 1
    while max_val // exp > 0:
        buckets: list[list[int]] = [[] for _ in range(10)]
        for x in arr:
            buckets[(x // exp) % 10].append(x)
        arr = [x for bucket in buckets for x in bucket]
        exp *= 10
    return arr
