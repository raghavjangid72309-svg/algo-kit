from algo_kit.arrays_extra.ar_03 import suffix_max


def test_ar_03() -> None:
    assert suffix_max([3, 1, 4, 2, 9]) == [9, 9, 9, 9, 9]
    assert suffix_max([]) == []
