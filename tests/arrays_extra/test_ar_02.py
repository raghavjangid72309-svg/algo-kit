from algo_kit.arrays_extra.ar_02 import prefix_max


def test_ar_02() -> None:
    assert prefix_max([3, 1, 4, 2, 9]) == [3, 3, 4, 4, 9]
    assert prefix_max([]) == []
