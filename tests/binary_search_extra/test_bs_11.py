from algo_kit.binary_search_extra.bs_11 import first_true


def test_bs_11() -> None:
    assert first_true(0, 100, lambda x: x * x >= 50) == 8
    assert first_true(0, 5, lambda x: x > 10) is None
