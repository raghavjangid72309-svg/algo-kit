from __future__ import annotations
def subarrays_div_by_k(nums: list[int], k: int) -> int:
    if k == 0: raise ValueError("k must be non-zero")
    rem, curr, ans = {0: 1}, 0, 0
    for x in nums:
        curr = (curr + x) % k
        ans += rem.get(curr, 0)
        rem[curr] = rem.get(curr, 0) + 1
    return ans
