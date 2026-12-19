"""Find middle node of a linked list."""

from __future__ import annotations

from algo_kit.linked_list.node import ListNode


def middle_node(head: ListNode | None) -> ListNode | None:
    """Return middle node (second middle on even length)."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        assert slow is not None
        slow = slow.next
        fast = fast.next.next
    return slow
