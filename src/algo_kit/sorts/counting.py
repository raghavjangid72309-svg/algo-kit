"""Counting sort implementation for non-negative integers."""

from __future__ import annotations


def counting_sort(items: list[int]) -> list[int]:
    """Return a new list of non-negative integers sorted with counting sort."""
    if not items:
        return []
    if any(x < 0 for x in items):
        raise ValueError("counting_sort requires non-negative integers")
    max_val = max(items)
    counts = [0] * (max_val + 1)
    for item in items:
        counts[item] += 1
    result: list[int] = []
    for value, count in enumerate(counts):
        result.extend([value] * count)
    return result
