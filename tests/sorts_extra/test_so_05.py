from algo_kit.sorts_extra.so_05 import cycle_sort


def test_so_05() -> None:
    assert cycle_sort([5, 2, 4, 1, 3]) == [1, 2, 3, 4, 5]
