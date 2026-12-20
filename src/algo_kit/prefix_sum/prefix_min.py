from __future__ import annotations
def prefix_mins(nums: list[int]) -> list[int]:
    out: list[int] = []
    for x in nums:
        out.append(x if not out else min(out[-1], x))
    return out
