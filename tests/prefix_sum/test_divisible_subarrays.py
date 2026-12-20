from algo_kit.prefix_sum.divisible_subarrays import subarrays_div_by_k

def test_subarrays_div_by_k() -> None:
    assert subarrays_div_by_k([4, 5, 0, -2, -3, 1], 5) == 7
