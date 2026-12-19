from algo_kit.linked_list.cycle import has_cycle
from algo_kit.linked_list.node import ListNode, from_list


def test_has_cycle() -> None:
    assert has_cycle(from_list([1, 2, 3])) is False
    a = ListNode(1)
    b = ListNode(2)
    a.next = b
    b.next = a
    assert has_cycle(a) is True
