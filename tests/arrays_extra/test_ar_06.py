from algo_kit.arrays_extra.ar_06 import sort_colors


def test_ar_06() -> None:
    assert sort_colors([2, 0, 2, 1, 1, 0]) == [0, 0, 1, 1, 2, 2]
