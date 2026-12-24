from algo_kit.binary_search_extra.bs_15 import median_sorted_arrays


def test_bs_15() -> None:
    assert median_sorted_arrays([1, 3], [2]) == 2.0
    assert median_sorted_arrays([1, 2], [3, 4]) == 2.5
