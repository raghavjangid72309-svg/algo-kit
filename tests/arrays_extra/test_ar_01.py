from algo_kit.arrays_extra.ar_01 import max_subarray_sum


def test_max_subarray_sum_mixed() -> None:
    assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6


def test_max_subarray_sum_all_negative() -> None:
    assert max_subarray_sum([-5, -2, -9]) == -2
