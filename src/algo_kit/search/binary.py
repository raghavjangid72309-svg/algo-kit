"""Binary search implementation."""

from __future__ import annotations

from typing import TypeVar

T = TypeVar("T")


def binary_search(items: list[T], target: T) -> int:
    """Return an index of target in a sorted list, or -1 if not found."""
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:  # type: ignore[operator]
            low = mid + 1
        else:
            high = mid - 1
    return -1
