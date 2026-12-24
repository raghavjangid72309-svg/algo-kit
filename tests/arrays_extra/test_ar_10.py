from algo_kit.arrays_extra.ar_10 import merge_sorted


def test_ar_10() -> None:
    assert merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
