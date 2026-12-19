"""Quick sort implementation."""

from __future__ import annotations

from typing import TypeVar

T = TypeVar("T")


def quick_sort(items: list[T]) -> list[T]:
    """Return a new list sorted with quick sort."""
    if len(items) <= 1:
        return list(items)
    pivot = items[len(items) // 2]
    left = [x for x in items if x < pivot]  # type: ignore[operator]
    middle = [x for x in items if x == pivot]
    right = [x for x in items if x > pivot]  # type: ignore[operator]
    return quick_sort(left) + middle + quick_sort(right)
