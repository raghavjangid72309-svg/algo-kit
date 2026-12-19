"""Reverse a singly linked list."""

from __future__ import annotations

from algo_kit.linked_list.node import ListNode


def reverse_list(head: ListNode | None) -> ListNode | None:
    """Reverse linked list in-place and return new head."""
    prev: ListNode | None = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev
