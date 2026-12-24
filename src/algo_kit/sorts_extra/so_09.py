"""Pancake sort using prefix reversals."""

from __future__ import annotations


def pancake_sort(nums: list[int]) -> list[int]:
    """Return a new sorted list using prefix flips."""
    arr = list(nums)
    for size in range(len(arr), 1, -1):
        max_idx = max(range(size), key=lambda i: arr[i])
        if max_idx == size - 1:
            continue
        if max_idx > 0:
            arr[: max_idx + 1] = reversed(arr[: max_idx + 1])
        arr[:size] = reversed(arr[:size])
    return arr
