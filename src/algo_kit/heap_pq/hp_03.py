from __future__ import annotations

import heapq
def solve(nums: list[int]) -> int:
    h = list(nums)
    heapq.heapify(h)
    return heapq.heappop(h) if h else 0
