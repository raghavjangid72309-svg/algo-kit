from algo_kit.linked_list.merge_sorted import merge_two_lists
from algo_kit.linked_list.node import from_list, to_list


def test_merge_two_lists() -> None:
    merged = merge_two_lists(from_list([1, 2, 4]), from_list([1, 3, 4]))
    assert to_list(merged) == [1, 1, 2, 3, 4, 4]
