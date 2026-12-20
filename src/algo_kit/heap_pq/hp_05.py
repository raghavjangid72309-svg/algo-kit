from __future__ import annotations

import heapq
def solve(a: list[int], b: list[int]) -> list[int]:
    return list(heapq.merge(a, b))
