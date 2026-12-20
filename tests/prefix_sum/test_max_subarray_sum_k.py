from algo_kit.prefix_sum.max_subarray_sum_k import max_len_subarray_sum_le_k

def test_max_len_subarray_sum_le_k() -> None:
    assert max_len_subarray_sum_le_k([1, -1, 5, -2, 3], 3) == 4
