"""Cycle detection in a linked list."""

from __future__ import annotations

from algo_kit.linked_list.node import ListNode


def has_cycle(head: ListNode | None) -> bool:
    """Return True if the linked list contains a cycle."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        assert slow is not None
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
