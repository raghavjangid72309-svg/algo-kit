"""Bucket sort for floats in [0, 1)."""

from __future__ import annotations


def bucket_sort_unit(nums: list[float]) -> list[float]:
    """Sort floats in [0, 1) using buckets."""
    if not nums:
        return []
    n = len(nums)
    buckets: list[list[float]] = [[] for _ in range(n)]
    for x in nums:
        if not (0.0 <= x < 1.0):
            raise ValueError("values must be in [0, 1)")
        idx = int(x * n)
        buckets[idx].append(x)
    out: list[float] = []
    for bucket in buckets:
        out.extend(sorted(bucket))
    return out
