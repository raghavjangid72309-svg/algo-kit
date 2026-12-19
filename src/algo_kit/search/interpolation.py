"""Interpolation search implementation for uniformly distributed integers."""

from __future__ import annotations


def interpolation_search(items: list[int], target: int) -> int:
    """Return an index of target in a sorted integer list, or -1."""
    low, high = 0, len(items) - 1
    while low <= high and items[low] <= target <= items[high]:
        if items[high] == items[low]:
            return low if items[low] == target else -1
        pos = low + ((target - items[low]) * (high - low)) // (items[high] - items[low])
        if items[pos] == target:
            return pos
        if items[pos] < target:
            low = pos + 1
        else:
            high = pos - 1
    return -1
