"""Singly linked list implementation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Iterator, Optional, TypeVar

T = TypeVar("T")


@dataclass
class _Node(Generic[T]):
    value: T
    next: Optional[_Node[T]] = None


class LinkedList(Generic[T]):
    """Singly linked list supporting prepend, append, and iteration."""

    def __init__(self) -> None:
        self._head: Optional[_Node[T]] = None
        self._size = 0

    def prepend(self, value: T) -> None:
        self._head = _Node(value, self._head)
        self._size += 1

    def append(self, value: T) -> None:
        node = _Node(value)
        self._size += 1
        if self._head is None:
            self._head = node
            return
        curr = self._head
        while curr.next is not None:
            curr = curr.next
        curr.next = node

    def __iter__(self) -> Iterator[T]:
        curr = self._head
        while curr is not None:
            yield curr.value
            curr = curr.next

    def __len__(self) -> int:
        return self._size
