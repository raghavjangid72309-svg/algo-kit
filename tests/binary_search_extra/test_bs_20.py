from algo_kit.binary_search_extra.bs_20 import min_ship_capacity


def test_bs_20() -> None:
    assert min_ship_capacity([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
