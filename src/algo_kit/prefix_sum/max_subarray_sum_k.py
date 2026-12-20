from __future__ import annotations

def max_len_subarray_sum_le_k(nums: list[int], k: int) -> int:
    prefix = 0
    best = 0
    min_prefix = [(0, -1)]
    for i, x in enumerate(nums):
        prefix += x
        lo, hi = 0, len(min_prefix)
        target = prefix - k
        while lo < hi:
            mid = (lo + hi) // 2
            if min_prefix[mid][0] < target:
                lo = mid + 1
            else:
                hi = mid
        if lo < len(min_prefix):
            best = max(best, i - min_prefix[lo][1])
        if prefix < min_prefix[-1][0]:
            min_prefix.append((prefix, i))
    return best
