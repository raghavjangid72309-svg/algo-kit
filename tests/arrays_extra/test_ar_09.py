from algo_kit.arrays_extra.ar_09 import first_missing_positive


def test_ar_09() -> None:
    assert first_missing_positive([3, 4, -1, 1]) == 2
    assert first_missing_positive([1, 2, 0]) == 3
