from algo_kit.sorts_extra.so_06 import count_inversions


def test_so_06() -> None:
    assert count_inversions([2, 4, 1, 3, 5]) == 3
    assert count_inversions([1, 2, 3]) == 0
