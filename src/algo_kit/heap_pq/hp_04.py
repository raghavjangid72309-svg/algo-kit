from __future__ import annotations

import heapq
def solve(nums: list[int]) -> int:
    h = [-x for x in nums]
    heapq.heapify(h)
    return -heapq.heappop(h) if h else 0
