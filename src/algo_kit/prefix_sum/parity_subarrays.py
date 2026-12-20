from __future__ import annotations

def count_odd_sum_subarrays(nums: list[int]) -> int:
    counts = [1, 0]
    parity = ans = 0
    for x in nums:
        parity ^= x & 1
        ans += counts[parity ^ 1]
        counts[parity] += 1
    return ans
