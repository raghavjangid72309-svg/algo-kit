from algo_kit.sorts_extra.so_01 import shell_sort


def test_so_01() -> None:
    assert shell_sort([64, 34, 25, 12, 22, 11, 90]) == [11, 12, 22, 25, 34, 64, 90]
    assert shell_sort([]) == []
