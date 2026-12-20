from algo_kit.prefix_sum.parity_subarrays import count_odd_sum_subarrays

def test_count_odd_sum_subarrays() -> None:
    assert count_odd_sum_subarrays([1, 3, 5]) == 4
