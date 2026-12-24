from algo_kit.binary_search_extra.bs_14 import nth_root_floor


def test_bs_14() -> None:
    assert nth_root_floor(81, 4) == 3
    assert nth_root_floor(100, 3) == 4
