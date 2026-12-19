from algo_kit.sliding_window.min_subarray import min_subarray_len


def test_min_subarray_len() -> None:
    assert min_subarray_len(7, [2, 3, 1, 2, 4, 3]) == 2
    assert min_subarray_len(100, [1, 2, 3]) == 0
