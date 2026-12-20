from __future__ import annotations

def solve(nums: list[int], k: int) -> int:
    return sum(1 for x in nums if x == k)
