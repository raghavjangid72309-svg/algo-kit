from __future__ import annotations

import heapq
def solve(nums: list[int], k: int) -> list[int]:
    return heapq.nsmallest(k, nums)
