"""Comb sort helper."""

from __future__ import annotations


def comb_sort(nums: list[int]) -> list[int]:
    """Return a new sorted list using Comb sort."""
    arr = list(nums)
    n = len(arr)
    gap = n
    shrink = 1.3
    swapped = True
    while gap > 1 or swapped:
        gap = max(1, int(gap / shrink))
        swapped = False
        for i in range(n - gap):
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
                swapped = True
    return arr
