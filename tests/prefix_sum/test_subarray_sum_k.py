from algo_kit.prefix_sum.subarray_sum_k import count_subarrays_with_sum

def test_count_subarrays_with_sum() -> None:
    assert count_subarrays_with_sum([1, 1, 1], 2) == 2
    assert count_subarrays_with_sum([1, -1, 0], 0) == 3
