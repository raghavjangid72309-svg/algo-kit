from algo_kit.sorts_extra.so_04 import comb_sort


def test_so_04() -> None:
    assert comb_sort([8, 4, 1, 56, 3, -44, 23, -6, 28, 0]) == [
        -44,
        -6,
        0,
        1,
        3,
        4,
        8,
        23,
        28,
        56,
    ]
