from __future__ import annotations

def solve(nums: list[int], target: int) -> int:
    return nums.index(target) if target in nums else -1
