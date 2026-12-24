"""K-th smallest absolute pair distance via binary search."""

from __future__ import annotations


def kth_smallest_pair_diff(nums: list[int], k: int) -> int:
    """Return k-th (1-indexed) smallest |nums[i] - nums[j]| for i < j."""
    arr = sorted(nums)
    n = len(arr)
    lo, hi = 0, arr[-1] - arr[0] if n > 1 else 0

    def count_le(dist: int) -> int:
        cnt = left = 0
        for right in range(n):
            while arr[right] - arr[left] > dist:
                left += 1
            cnt += right - left
        return cnt

    while lo < hi:
        mid = lo + (hi - lo) // 2
        if count_le(mid) >= k:
            hi = mid
        else:
            lo = mid + 1
    return lo
