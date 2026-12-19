from algo_kit.ds.linked_list import LinkedList


def test_linked_list_ops() -> None:
    ll: LinkedList[int] = LinkedList()
    ll.append(2)
    ll.append(3)
    ll.prepend(1)
    assert list(ll) == [1, 2, 3]
    assert len(ll) == 3
