from __future__ import annotations

def solve(nums: list[int]) -> list[int]:
    out = [0]
    for x in nums:
        out.append(out[-1] + x)
    return out
