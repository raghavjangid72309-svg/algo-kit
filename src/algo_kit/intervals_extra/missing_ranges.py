from __future__ import annotations
def find_missing_ranges(nums: list[int], lower: int, upper: int) -> list[list[int]]:
    out, prev = [], lower - 1
    for x in nums + [upper + 1]:
        if x - prev >= 2: out.append([prev + 1, x - 1])
        prev = x
    return out
