from algo_kit.binary_search_extra.bs_13 import isqrt_search


def test_bs_13() -> None:
    assert isqrt_search(0) == 0
    assert isqrt_search(50) == 7
