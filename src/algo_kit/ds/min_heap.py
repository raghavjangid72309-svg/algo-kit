"""Generic MinHeap wrapper around heapq."""

from __future__ import annotations

import heapq
from typing import Generic, TypeVar

T = TypeVar("T")


class MinHeap(Generic[T]):
    """Min-heap supporting push, pop, and peek."""

    def __init__(self) -> None:
        self._data: list[T] = []

    def push(self, item: T) -> None:
        heapq.heappush(self._data, item)

    def pop(self) -> T:
        if not self._data:
            raise IndexError("pop from empty heap")
        return heapq.heappop(self._data)

    def peek(self) -> T:
        if not self._data:
            raise IndexError("peek from empty heap")
        return self._data[0]

    def __len__(self) -> int:
        return len(self._data)
