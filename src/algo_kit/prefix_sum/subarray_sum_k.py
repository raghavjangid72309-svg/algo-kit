from __future__ import annotations
def count_subarrays_with_sum(nums: list[int], k: int) -> int:
    seen, curr, ans = {0: 1}, 0, 0
    for x in nums:
        curr += x
        ans += seen.get(curr - k, 0)
        seen[curr] = seen.get(curr, 0) + 1
    return ans
