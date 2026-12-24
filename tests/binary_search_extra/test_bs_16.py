from algo_kit.binary_search_extra.bs_16 import kth_smallest_pair_diff


def test_bs_16() -> None:
    assert kth_smallest_pair_diff([1, 3, 1], 1) == 0
    assert kth_smallest_pair_diff([1, 6, 1], 3) == 5
