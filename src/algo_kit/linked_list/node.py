"""Singly linked list node and helpers."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ListNode:
    val: int
    next: ListNode | None = None


def from_list(values: list[int]) -> ListNode | None:
    """Build a singly linked list from values."""
    head: ListNode | None = None
    tail: ListNode | None = None
    for v in values:
        node = ListNode(v)
        if head is None:
            head = tail = node
        else:
            assert tail is not None
            tail.next = node
            tail = node
    return head


def to_list(head: ListNode | None) -> list[int]:
    """Convert a linked list into a Python list."""
    out: list[int] = []
    cur = head
    while cur is not None:
        out.append(cur.val)
        cur = cur.next
    return out
