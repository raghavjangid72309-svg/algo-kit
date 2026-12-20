from __future__ import annotations
import heapq
def running_medians(nums: list[int]) -> list[float]:
    lo, hi, out = [], [], []
    for x in nums:
        heapq.heappush(lo, -x)
        heapq.heappush(hi, -heapq.heappop(lo))
        if len(hi) > len(lo): heapq.heappush(lo, -heapq.heappop(hi))
        out.append(-lo[0] if len(lo) > len(hi) else (-lo[0] + hi[0]) / 2.0)
    return out
