"""Heap sort implementation."""

from __future__ import annotations

import heapq
from typing import TypeVar

T = TypeVar("T")


def heap_sort(items: list[T]) -> list[T]:
    """Return a new list sorted using a min-heap."""
    heap = list(items)
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(len(heap))]
