from algo_kit.linked_list.middle import middle_node
from algo_kit.linked_list.node import from_list


def test_middle_node() -> None:
    mid = middle_node(from_list([1, 2, 3, 4, 5]))
    assert mid is not None and mid.val == 3
