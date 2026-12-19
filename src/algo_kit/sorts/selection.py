"""Selection sort implementation."""

from __future__ import annotations

from typing import TypeVar

T = TypeVar("T")


def selection_sort(items: list[T]) -> list[T]:
    """Return a new list sorted with selection sort."""
    arr = list(items)
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:  # type: ignore[operator]
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
