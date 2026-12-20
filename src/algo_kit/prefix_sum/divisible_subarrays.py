from __future__ import annotations

def subarrays_div_by_k(nums: list[int], k: int) -> int:
    if k == 0:
        raise ValueError("k must be non-zero")
    rem_count = {0: 1}
    curr = ans = 0
    for x in nums:
        curr = (curr + x) % k
        ans += rem_count.get(curr, 0)
        rem_count[curr] = rem_count.get(curr, 0) + 1
    return ans
