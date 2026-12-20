from __future__ import annotations

def solve(nums: list[int], target: int) -> int:
    return sum(1 for x in nums if x <= target)
