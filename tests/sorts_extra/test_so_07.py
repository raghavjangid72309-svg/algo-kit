from algo_kit.sorts_extra.so_07 import kth_smallest


def test_so_07() -> None:
    assert kth_smallest([7, 10, 4, 3, 20, 15], 3) == 7
