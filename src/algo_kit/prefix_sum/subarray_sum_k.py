from __future__ import annotations

def count_subarrays_with_sum(nums: list[int], k: int) -> int:
    seen = {0: 1}
    curr = count = 0
    for x in nums:
        curr += x
        count += seen.get(curr - k, 0)
        seen[curr] = seen.get(curr, 0) + 1
    return count
