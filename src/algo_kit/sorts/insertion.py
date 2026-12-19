"""Insertion sort implementation."""

from __future__ import annotations

from typing import TypeVar

T = TypeVar("T")


def insertion_sort(items: list[T]) -> list[T]:
    """Return a new list sorted with insertion sort."""
    arr = list(items)
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:  # type: ignore[operator]
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr
