"""Stable merge sort with custom key function."""

from __future__ import annotations

from collections.abc import Callable
from typing import TypeVar

T = TypeVar("T")


def merge_sort_by(items: list[T], key: Callable[[T], object]) -> list[T]:
    """Return a new list stably sorted by key(item)."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort_by(items[:mid], key)
    right = merge_sort_by(items[mid:], key)
    out: list[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out
