from algo_kit.binary_search_extra.bs_12 import last_false


def test_bs_12() -> None:
    assert last_false(0, 100, lambda x: x * x >= 50) == 7
    assert last_false(10, 20, lambda x: x >= 5) is None
