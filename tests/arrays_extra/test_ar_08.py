from algo_kit.arrays_extra.ar_08 import max_circular_subarray_sum


def test_ar_08() -> None:
    assert max_circular_subarray_sum([5, -3, 5]) == 10
    assert max_circular_subarray_sum([-3, -2, -3]) == -2
