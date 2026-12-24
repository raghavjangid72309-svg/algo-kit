from algo_kit.sorts_extra.so_02 import radix_sort_non_negative


def test_so_02() -> None:
    assert radix_sort_non_negative([170, 45, 75, 90, 802, 24, 2, 66]) == [
        2,
        24,
        45,
        66,
        75,
        90,
        170,
        802,
    ]
