from __future__ import annotations

def solve(nums: list[int]) -> int:
    acc = 0
    for x in nums:
        acc ^= x
    return acc
