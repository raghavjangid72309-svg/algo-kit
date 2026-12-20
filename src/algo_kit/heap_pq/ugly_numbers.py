from __future__ import annotations
import heapq
def nth_ugly_number(n: int) -> int:
    h, seen = [1], {1}
    val = 1
    for _ in range(n):
        val = heapq.heappop(h)
        for f in (2, 3, 5):
            nxt = val * f
            if nxt not in seen: seen.add(nxt); heapq.heappush(h, nxt)
    return val
