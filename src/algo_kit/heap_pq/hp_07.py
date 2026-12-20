from __future__ import annotations

def solve(nums: list[int]) -> int:
    return sum(sorted(nums)[-2:])
