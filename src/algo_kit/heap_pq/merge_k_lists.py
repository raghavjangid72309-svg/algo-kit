from __future__ import annotations
import heapq
def merge_k_sorted(lists: list[list[int]]) -> list[int]:
    return list(heapq.merge(*lists))
