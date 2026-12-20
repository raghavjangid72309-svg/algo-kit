from __future__ import annotations

def solve(nums: list[int]) -> list[int]:
    out, cur = [], 0
    for x in nums:
        cur = max(x, cur + x)
        out.append(cur)
    return out
