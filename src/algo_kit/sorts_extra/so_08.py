"""Sort a k-sorted (nearly sorted) array using a min-heap."""

from __future__ import annotations

import heapq


def sort_nearly_sorted(nums: list[int], k: int) -> list[int]:
    """Sort nums where each element is at most k steps from its sorted index."""
    if k < 0:
        raise ValueError("k must be non-negative")
    heap = nums[: k + 1]
    heapq.heapify(heap)
    out: list[int] = []
    for x in nums[k + 1 :]:
        out.append(heapq.heappop(heap))
        heapq.heappush(heap, x)
    while heap:
        out.append(heapq.heappop(heap))
    return out
