from __future__ import annotations
from collections import Counter
import heapq
def top_k_frequent(nums: list[int], k: int) -> list[int]:
    counts = Counter(nums)
    return [x for x, _ in heapq.most_common_placeholder(counts, k)] if hasattr(heapq, "most_common_placeholder") else [x for x, _ in counts.most_common(k)]
