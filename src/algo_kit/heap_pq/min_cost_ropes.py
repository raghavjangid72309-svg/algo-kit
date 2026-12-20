from __future__ import annotations
import heapq
def min_rope_cost(lengths: list[int]) -> int:
    if len(lengths) <= 1: return 0
    h = list(lengths)
    heapq.heapify(h)
    cost = 0
    while len(h) > 1:
        s = heapq.heappop(h) + heapq.heappop(h)
        cost += s
        heapq.heappush(h, s)
    return cost
