from __future__ import annotations

def solve(nums: list[int], target: int) -> int:
    return min(nums, key=lambda x: abs(x - target)) if nums else -1
