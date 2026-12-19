"""Double-ended queue (Deque) wrapper."""

from __future__ import annotations

from collections import deque
from typing import Generic, TypeVar

T = TypeVar("T")


class Deque(Generic[T]):
    """Generic double-ended queue."""

    def __init__(self) -> None:
        self._items: deque[T] = deque()

    def append_left(self, item: T) -> None:
        self._items.appendleft(item)

    def append_right(self, item: T) -> None:
        self._items.append(item)

    def pop_left(self) -> T:
        if not self._items:
            raise IndexError("pop from empty deque")
        return self._items.popleft()

    def pop_right(self) -> T:
        if not self._items:
            raise IndexError("pop from empty deque")
        return self._items.pop()

    def __len__(self) -> int:
        return len(self._items)
