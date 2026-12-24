"""Count contiguous subarrays with product strictly less than k."""

from __future__ import annotations


def num_subarray_product_less_than_k(nums: list[int], k: int) -> int:
    """Return count of positive-int subarrays with product < k."""
    if k <= 1:
        return 0
    prod = 1
    left = ans = 0
    for right, x in enumerate(nums):
        prod *= x
        while prod >= k:
            prod //= nums[left]
            left += 1
        ans += right - left + 1
    return ans
