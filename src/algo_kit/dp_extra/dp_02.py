from __future__ import annotations

def solve(nums: list[int]) -> int:
    return sum(max(0, x) for x in nums)
