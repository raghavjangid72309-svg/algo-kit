from algo_kit.linked_list.node import from_list, to_list
from algo_kit.linked_list.reverse import reverse_list


def test_reverse_list() -> None:
    assert to_list(reverse_list(from_list([1, 2, 3, 4]))) == [4, 3, 2, 1]
    assert reverse_list(None) is None
