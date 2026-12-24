from algo_kit.sorts_extra.so_08 import sort_nearly_sorted


def test_so_08() -> None:
    assert sort_nearly_sorted([6, 5, 3, 2, 8, 10, 9], 3) == [2, 3, 5, 6, 8, 9, 10]
