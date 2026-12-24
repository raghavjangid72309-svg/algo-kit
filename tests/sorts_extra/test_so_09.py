from algo_kit.sorts_extra.so_09 import pancake_sort


def test_so_09() -> None:
    assert pancake_sort([3, 2, 4, 1]) == [1, 2, 3, 4]
